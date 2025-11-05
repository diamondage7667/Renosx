from fastapi import FastAPI, Request, HTTPException, Form
from fastapi.responses import HTMLResponse, StreamingResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import os
from pathlib import Path
import httpx
import asyncio
from typing import Any, Dict, List, Optional, Tuple

from ui_config import API_BASE, CARTESIA_API_KEY, CARTESIA_API_VERSION, CARTESIA_AGENT_ID
from repository import Repo
from transcript_extractor import get_extractor

# Initialize FastAPI app
app = FastAPI(title="Renos Call Dashboard")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# For static files in Vercel, we'll serve them from the root
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

# Initialize repository
db_path = "./ui_state.db"
repo = Repo(db_url=f"sqlite+aiosqlite:///{db_path}")

# Standard renovation categories used for tagging
CATEGORIES: List[str] = [
    "Concrete and Drain",
    "Foundations",
    "Windows and Doors",
    "Drywall and Insulation",
    "Finish Trim Carpentry",
    "Rough Carpentry",
    "Plumbing",
    "HVAC",
    "Stairs and Railings",
    "Electrical",
    "Roofing",
    "Siding",
    "Flooring",
    "Kitchen Cabinets",
    "Painting",
    "Masonry",
    "Landscaping",
]


@app.on_event("startup")
async def _startup() -> None:
    await repo.init()


def _auth_headers() -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {CARTESIA_API_KEY}",
        "Cartesia-Version": CARTESIA_API_VERSION,
    }


async def fetch_calls(expand_transcript: bool = True, limit: int = 50) -> Dict[str, Any]:
    params = {
        "agent_id": CARTESIA_AGENT_ID,
        "limit": str(limit),
    }
    if expand_transcript:
        params["expand"] = "transcript"
    async with httpx.AsyncClient(base_url=API_BASE, headers=_auth_headers(), timeout=30.0) as client:
        r = await client.get("/agents/calls", params=params)
        if r.status_code != 200:
            raise HTTPException(status_code=502, detail=f"Cartesia calls fetch failed: {r.text}")
        return r.json()


async def fetch_call(call_id: str) -> Dict[str, Any]:
    async with httpx.AsyncClient(base_url=API_BASE, headers=_auth_headers(), timeout=30.0) as client:
        r = await client.get(f"/agents/calls/{call_id}")
        if r.status_code != 200:
            raise HTTPException(status_code=502, detail=f"Cartesia call fetch failed: {r.text}")
        return r.json()


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request) -> HTMLResponse:
    calls_payload = await fetch_calls(expand_transcript=True, limit=50)
    calls: List[Dict[str, Any]] = calls_payload.get("data", [])

    # Join with local metadata for category/accepted
    metas: Dict[str, Any] = {}
    for c in calls:
        cid = c.get("id")
        if not cid:
            continue
        meta = await repo.get_call_meta(cid)
        metas[cid] = meta

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "calls": calls,
            "metas": metas,
        },
    )


def _extract_name_address(transcript: Optional[List[Dict[str, Any]]]) -> Tuple[Optional[str], Optional[str]]:
    if not transcript:
        return None, None
    import re

    name_candidates: List[str] = []
    addr_candidates: List[str] = []

    name_patterns = [
        r"\bmy name is\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
        r"\bthis is\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
        r"\bi am\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)",
    ]
    addr_pattern = re.compile(
        r"\b\d{1,6}\s+[A-Za-z0-9\.\-'\s]{1,40}\s(Street|St|Road|Rd|Avenue|Ave|Boulevard|Blvd|Lane|Ln|Drive|Dr|Court|Ct|Circle|Cir|Way|Terrace|Ter|Place|Pl)\b(?:[^\n]{0,40})",
        re.IGNORECASE,
    )

    for turn in transcript:
        text = (turn.get("text") or "").strip()
        if not text:
            continue
        lowered = text.lower()
        if turn.get("role") == "user":
            for p in name_patterns:
                m = re.search(p, lowered, flags=re.IGNORECASE)
                if m:
                    span = m.span(1)
                    name_candidates.append(text[span[0]:span[1]].strip())
            for m in addr_pattern.finditer(text):
                addr_candidates.append(m.group(0).strip().rstrip(".,"))

    name_suggest = name_candidates[0] if name_candidates else None
    addr_suggest = addr_candidates[0] if addr_candidates else None
    return name_suggest, addr_suggest


def _extract_category(transcript: Optional[List[Dict[str, Any]]]) -> Optional[str]:
    if not transcript:
        return None
    lowered_text = "\n".join([(t.get("text") or "").lower() for t in transcript if t.get("text")])
    keyword_map = {
        "concrete": "Concrete and Drain",
        "drain": "Concrete and Drain",
        "foundation": "Foundations",
        "window": "Windows and Doors",
        "door": "Windows and Doors",
        "drywall": "Drywall and Insulation",
        "insulation": "Drywall and Insulation",
        "trim": "Finish Trim Carpentry",
        "carpentry": "Rough Carpentry",
        "plumb": "Plumbing",
        "hvac": "HVAC",
        "stair": "Stairs and Railings",
        "electric": "Electrical",
        "roof": "Roofing",
        "siding": "Siding",
        "floor": "Flooring",
        "kitchen": "Kitchen Cabinets",
        "paint": "Painting",
        "masonry": "Masonry",
        "landscap": "Landscaping",
    }
    for kw, cat in keyword_map.items():
        if kw in lowered_text:
            return cat
    return None


@app.get("/calls/{call_id}", response_class=HTMLResponse)
async def call_detail(request: Request, call_id: str) -> HTMLResponse:
    call = await fetch_call(call_id)
    meta = await repo.get_call_meta(call_id)
    
    # Auto-extract if not already extracted
    if meta is None or meta.call_quality is None:
        transcript = call.get("transcript", [])
        if transcript:
            try:
                extractor = get_extractor()
                extracted = extractor.extract_from_transcript(transcript)
                
                await repo.upsert_call_meta(
                    call_id,
                    category=extracted.category,
                    homeowner_name=extracted.homeowner_name,
                    homeowner_address=extracted.homeowner_address,
                    homeowner_phone=extracted.homeowner_phone,
                    project_description=extracted.project_description,
                    urgency=extracted.urgency,
                    budget_mentioned=extracted.budget_mentioned,
                    budget_range=extracted.budget_range,
                    call_quality=extracted.call_quality,
                    ready_to_schedule=extracted.ready_to_schedule,
                    date_scheduled=extracted.date_scheduled,
                )
                
                # Fetch the updated meta
                meta = await repo.get_call_meta(call_id)
            except Exception as e:
                # If extraction fails, continue to show the page without extracted data
                print(f"Auto-extraction failed for call {call_id}: {e}")
    
    suggested_name, suggested_addr = _extract_name_address(call.get("transcript"))
    suggested_cat = _extract_category(call.get("transcript"))
    return templates.TemplateResponse(
        "call_detail.html",
        {
            "request": request,
            "call": call,
            "meta": meta,
            "categories": CATEGORIES,
            "suggested_name": suggested_name,
            "suggested_address": suggested_addr,
            "suggested_category": suggested_cat,
        },
    )


@app.get("/calls/{call_id}/audio")
async def call_audio(call_id: str) -> StreamingResponse:
    async with httpx.AsyncClient(base_url=API_BASE, headers=_auth_headers(), timeout=None) as client:
        r = await client.get(f"/agents/calls/{call_id}/audio")
        if r.status_code != 200 and r.status_code != 204:
            raise HTTPException(status_code=502, detail=f"Cartesia audio fetch failed: {r.text}")
        # Cartesia streams WAV
        return StreamingResponse(r.aiter_bytes(), media_type="audio/wav")


@app.post("/calls/{call_id}/categorize")
async def set_category(
    call_id: str,
    category: Optional[str] = Form(None),
    category_select: Optional[str] = Form(None),
    category_custom: Optional[str] = Form(None),
    homeowner_name: Optional[str] = Form(None),
    homeowner_address: Optional[str] = Form(None),
) -> RedirectResponse:
    final_category = category or category_custom or category_select
    await repo.upsert_call_meta(
        call_id,
        category=final_category,
        homeowner_name=homeowner_name,
        homeowner_address=homeowner_address,
    )
    return RedirectResponse(url=f"/calls/{call_id}", status_code=303)


@app.post("/calls/{call_id}/accept")
async def accept_lead(call_id: str) -> RedirectResponse:
    await repo.upsert_call_meta(call_id, accepted=True)
    return RedirectResponse(url=f"/calls/{call_id}", status_code=303)


@app.post("/calls/{call_id}/extract")
async def extract_call_data(call_id: str) -> RedirectResponse:
    """Extract structured data from call transcript using Gemini AI"""
    call = await fetch_call(call_id)
    transcript = call.get("transcript", [])
    
    if not transcript:
        raise HTTPException(status_code=400, detail="No transcript available for this call")
    
    try:
        extractor = get_extractor()
        extracted = extractor.extract_from_transcript(transcript)
        
        await repo.upsert_call_meta(
            call_id,
            category=extracted.category,
            homeowner_name=extracted.homeowner_name,
            homeowner_address=extracted.homeowner_address,
            homeowner_phone=extracted.homeowner_phone,
            project_description=extracted.project_description,
            urgency=extracted.urgency,
            budget_mentioned=extracted.budget_mentioned,
            budget_range=extracted.budget_range,
            call_quality=extracted.call_quality,
            ready_to_schedule=extracted.ready_to_schedule,
            date_scheduled=extracted.date_scheduled,
        )
        
        return RedirectResponse(url=f"/calls/{call_id}", status_code=303)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Extraction failed: {str(e)}")


# Add a root endpoint
@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return RedirectResponse(url="/dashboard")

# This is needed for Vercel to detect the app
app = app

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("ui_server:app", host="0.0.0.0", port=5000, reload=True)
