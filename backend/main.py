from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from memory.memory_manager import save_memory
from services.llm_service import generate_response
from routes.website_routes import router as website_router
from routes.dashboard import router as dashboard_router
from routes.live_data import router as live_router
from fastapi import APIRouter
from services.weather_service import get_weather

from routes.agents import (
    save_agent,
    get_agents
)

router = APIRouter()

app = FastAPI()
app.include_router(website_router)
app.include_router(dashboard_router)
app.include_router(live_router)
# Serve frontend static files
frontend_path = Path(__file__).parent.parent / "frontend"
if frontend_path.exists():
    # Mount the CSS and JS directories
    css_path = frontend_path / "css"
    if css_path.exists():
        app.mount("/css", StaticFiles(directory=str(css_path)), name="css")
    
    js_path = frontend_path / "js"
    if js_path.exists():
        app.mount("/js", StaticFiles(directory=str(js_path)), name="js")
    
    assets_path = frontend_path / "assets"
    if assets_path.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_path)), name="assets")

app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

@app.get("/")
def home():
    from fastapi.responses import FileResponse
    frontend_index = Path(__file__).parent.parent / "frontend" / "index.html"
    if frontend_index.exists():
        return FileResponse(frontend_index)
    return {"status": "Vibrantic AI Running"}

@app.post("/chat")
async def chat(data: dict):

    user_message = data.get("message")

    save_memory("user", user_message)

    from agents.agent_router import route

    agent_response = route(user_message)

    if agent_response:
        ai_response = agent_response
    else:
        ai_response = generate_response(user_message)

    save_memory("assistant", ai_response)

    return {
        "response": ai_response
    }
    
    
@app.post("/create-agent")
async def create_agent(data: dict):

    agent = {
        "name": data.get("name"),
        "type": data.get("type"),
        "description": data.get("description")
    }

    save_agent(agent)

    return {
        "status": "success",
        "agent": agent
    }
    
    
@app.post("/security-scan")
async def security_scan(data: dict):

    domain = data.get("domain")

    return {
        "domain": domain,
        "risk_score": 22,
        "status": "Low Risk",
        "issues": [
            "Missing SPF record",
            "Open port detected",
            "No DMARC policy"
        ]
    }
    
@app.post("/smart-email")
async def smart_email(data: dict):

    prompt = data.get("prompt")

    email = generate_response(
        f"""
Write a professional email based on:

{prompt}

Only return the email.
"""
    )

    return {
        "email": email
    }
    
@app.get("/memory")
async def get_memory():

    from memory.memory_manager import load_memory

    return load_memory()

    
@app.get("/agents")
async def agents():

    return get_agents()
  

