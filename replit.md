# Overview

This is a home renovation/repair voice agent application built using the Cartesia Line SDK and Google Gemini for conversational AI. The agent conducts inbound calls to collect details about renovation projects, including customer information, project specifics, and categorization. It includes a web-based dashboard for viewing call transcripts, categorizing leads, and managing homeowner information.

The system now includes **AI-powered structured data extraction** using Gemini's structured output capabilities to automatically extract key information from call transcripts including homeowner details, project descriptions, urgency levels, budget information, and call quality assessments.

The system is deployed on Replit with both the voice agent backend and web UI components. The voice agent uses Gemini 2.5 Flash Lite for natural language processing and Cartesia's infrastructure for voice synthesis and telephony.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Voice Agent System

The core voice agent follows an event-driven architecture using the Line SDK pattern:

**Event-Driven Flow**: The application uses a pub/sub pattern where components communicate through typed events (`UserTranscriptionReceived`, `AgentResponse`, etc.). The central Bus routes messages between components without tight coupling.

**Node-Based Processing**: The `ChatNode` (inheriting from `ReasoningNode`) contains the conversation logic. It processes user transcriptions through the Gemini API and yields `AgentResponse` events that get converted to speech.

**Bridge-Based Routing**: The `Bridge` component connects the chat node to the event system. Routes define what happens when specific events occur (e.g., when user stops speaking, generate a response).

**Streaming Responses**: The agent uses async generators to stream responses from Gemini, enabling low-latency, natural conversation flow. Users can interrupt the agent mid-response.

**Call Lifecycle Management**: Each incoming call creates a new `VoiceAgentSystem` instance that orchestrates the node, bridge, and event routing for that specific conversation.

## LLM Integration

**Model Selection**: Uses Gemini 2.5 Flash Lite by default with thinking disabled (thinking_budget=0) for faster responses suitable for voice interactions.

**System Prompting**: Combines multiple prompt components:
- Agent-specific instructions from `AGENT_PROMPT` (home renovation role)
- Contextual information (datetime, location)
- Voice-specific restrictions (no emojis, formatting, concise responses)
- Conditional goodbye handling (Gemini 2.5 Flash Lite uses message-based ending rather than tool calling)

**Context Management**: The `ReasoningNode` base class automatically manages conversation history, limiting context to the last 100 turns to prevent token overflow.

## Web Dashboard

**FastAPI Backend**: Serves both API endpoints and HTML templates. Uses Jinja2 for server-side rendering of call listings and detail pages.

**Database Layer**: SQLModel-based repository pattern with async SQLite database for storing call metadata (categories, homeowner names, addresses, acceptance status, and AI-extracted structured data).

**Call Data Integration**: Fetches live call data from Cartesia's API using the configured agent ID and API key, then enriches it with local metadata from the database.

**AI-Powered Data Extraction**: Uses Gemini 2.5 Flash with structured outputs to automatically extract:
- Homeowner name, address, and phone number
- Project category and description
- Urgency level (urgent, soon, flexible, planning)
- Budget information (mentioned status and range)
- Call quality assessment (excellent, good, fair, poor)
- Ready-to-schedule indicator

**Form-Based Categorization**: Provides UI for categorizing calls into predefined renovation types (Concrete, Windows, Plumbing, etc.) and marking leads as accepted/rejected. Can be pre-populated with AI-extracted data.

## Deployment Architecture

**Replit Deployment**: Optimized for Replit environment with:
- FastAPI server bound to 0.0.0.0:5000 (required for Replit proxy)
- Local SQLite database (./ui_state.db) for persistent storage
- Workflow-based process management
- Environment variable management via Replit Secrets

**Legacy Vercel Support**: Original Vercel deployment configuration maintained in codebase:
- Mangum adapter for ASGI-to-Lambda translation (unused on Replit)
- api/[...path].py serverless function wrapper (unused on Replit)
- vercel.json routing configuration (unused on Replit)

**Static Asset Management**: Separate static file serving for CSS via FastAPI's StaticFiles.

# External Dependencies

## Cartesia Platform

**Voice Infrastructure**: The application relies on Cartesia's Line SDK for:
- WebSocket-based telephony connections
- Speech-to-text transcription (STT)
- Text-to-speech synthesis (TTS) with Sonic 3 model
- Call management and recording
- Agent deployment and phone number provisioning

**API Integration**: Uses Cartesia's REST API for:
- Listing calls for the configured agent
- Retrieving call transcripts and metadata
- Downloading call audio recordings
- Managing deployments and phone numbers

**Authentication**: Requires `CARTESIA_API_KEY` for server-to-server API calls and `CARTESIA_AGENT_ID` to identify the specific agent instance.

## Google Gemini

**Conversational AI**: Uses Google's GenAI SDK (`google-genai` package) for:
- Natural language understanding and generation during calls
- Streaming response generation for voice interactions
- Tool calling capabilities (conditionally enabled)
- Multi-turn conversation management

**Structured Data Extraction**: Leverages Gemini 2.5 Flash with structured outputs for:
- Post-call transcript analysis with JSON schema validation
- Pydantic-based model definitions for type-safe extraction
- Temperature 0.1 for consistent, accurate data extraction
- Thinking disabled for faster processing

**Model Configuration**:
- Voice Agent: `gemini-2.5-flash-lite` (temperature 0.7, thinking disabled)
- Data Extraction: `gemini-2.5-flash` (temperature 0.1, thinking disabled, JSON schema)

**Authentication**: Requires `GEMINI_API_KEY` environment variable.

## Database

**SQLModel + SQLite**: Uses SQLModel (Pydantic + SQLAlchemy) with async SQLite via aiosqlite:
- `CallMeta` model stores call-specific metadata not in Cartesia's system
- Async session management for non-blocking database operations
- Automatic table creation on initialization
- Upsert operations for updating existing call metadata

**Schema**: The `CallMeta` table tracks:
- call_id (unique identifier, indexed)
- category (renovation type, indexed)
- accepted (lead qualification status, indexed)
- homeowner_name, homeowner_address, and homeowner_phone
- project_description (AI-extracted summary)
- urgency (urgent/soon/flexible/planning)
- budget_mentioned (boolean) and budget_range
- call_quality (excellent/good/fair/poor)
- ready_to_schedule (boolean indicator)
- created_at and updated_at timestamps

## Serverless Runtime

**Vercel Platform**: Deployment configuration for serverless execution:
- Python 3.12 runtime
- Mangum adapter for ASGI-to-Lambda translation
- Function-based routing with catch-all pattern
- Environment variable management for secrets

**Dependencies**: Core packages include:
- fastapi, uvicorn for web framework
- sqlmodel, aiosqlite for database
- httpx for HTTP client operations
- jinja2 for template rendering
- python-dotenv for local environment management
- loguru for structured logging