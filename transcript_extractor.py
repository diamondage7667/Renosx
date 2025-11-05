from pydantic import BaseModel, Field
from typing import Optional, Literal
from google import genai
from google.genai import types
import os


class CallExtraction(BaseModel):
    """Structured data extracted from a home renovation call transcript"""
    
    homeowner_name: Optional[str] = Field(
        default=None,
        description="The full name of the homeowner calling about the renovation project"
    )
    
    homeowner_address: Optional[str] = Field(
        default=None,
        description="The complete street address of the property needing renovation"
    )
    
    homeowner_phone: Optional[str] = Field(
        default=None,
        description="The phone number of the homeowner"
    )
    
    category: Optional[Literal[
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
        "Landscaping"
    ]] = Field(
        default=None,
        description="The primary category of renovation work needed, based on what the homeowner describes"
    )
    
    project_description: Optional[str] = Field(
        default=None,
        description="A brief summary of the renovation or repair work needed (1-2 sentences)"
    )
    
    urgency: Optional[Literal["urgent", "soon", "flexible", "planning"]] = Field(
        default=None,
        description="How soon the homeowner needs the work done"
    )
    
    budget_mentioned: bool = Field(
        default=False,
        description="Whether the homeowner mentioned a budget or price range"
    )
    
    budget_range: Optional[str] = Field(
        default=None,
        description="The budget or price range mentioned by the homeowner, if any"
    )
    
    call_quality: Literal["excellent", "good", "fair", "poor"] = Field(
        description="Overall quality of the call based on information completeness"
    )
    
    ready_to_schedule: bool = Field(
        description="Whether the homeowner seems ready to schedule an appointment or get a quote"
    )
    
    date_scheduled: Optional[str] = Field(
        default=None,
        description="The specific date or timeframe when the homeowner wants the work scheduled, if mentioned (e.g., 'next week', 'March 15', 'as soon as possible')"
    )


class TranscriptExtractor:
    """Extracts structured information from call transcripts using Gemini"""
    
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-2.5-flash"
    
    def extract_from_transcript(self, transcript: list[dict]) -> CallExtraction:
        """
        Extract structured data from a call transcript.
        
        Args:
            transcript: List of transcript turns with 'role' and 'text' fields
            
        Returns:
            CallExtraction object with extracted data
        """
        if not transcript:
            return CallExtraction(
                call_quality="poor",
                ready_to_schedule=False
            )
        
        transcript_text = self._format_transcript(transcript)
        
        prompt = f"""You are analyzing a phone call transcript between a home renovation agent and a potential customer.
Extract all relevant information from this call transcript.

TRANSCRIPT:
{transcript_text}

Extract the following information:
- Homeowner's name (if provided)
- Property address (if provided)
- Phone number (if different from the calling number)
- Primary renovation category (choose the best match from the available options)
- Brief project description
- Urgency/timeline
- Budget information
- Overall call quality (excellent if all key info collected, good if most info collected, fair if some info missing, poor if minimal info)
- Whether the customer seems ready to move forward with scheduling or getting a quote
- Any specific date or timeframe mentioned for when they want the work done

If information is not mentioned in the transcript, leave those fields as null/None."""

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=CallExtraction.model_json_schema(),
                    thinking_config=types.ThinkingConfig(thinking_budget=0),
                    temperature=0.1
                )
            )
            
            import json
            extracted_data = json.loads(response.text)
            return CallExtraction(**extracted_data)
            
        except Exception as e:
            print(f"Error extracting from transcript: {e}")
            return CallExtraction(
                call_quality="poor",
                ready_to_schedule=False
            )
    
    def _format_transcript(self, transcript: list[dict]) -> str:
        """Format transcript list into readable text"""
        lines = []
        for turn in transcript:
            role = turn.get("role", "unknown").upper()
            text = turn.get("text", "").strip()
            if text:
                lines.append(f"{role}: {text}")
        return "\n".join(lines)


def get_extractor() -> TranscriptExtractor:
    """Get a singleton instance of the transcript extractor"""
    if not hasattr(get_extractor, "_instance"):
        get_extractor._instance = TranscriptExtractor()
    return get_extractor._instance
