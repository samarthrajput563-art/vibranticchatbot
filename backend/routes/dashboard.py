from fastapi import APIRouter
from memory.memory_manager import load_memory
from routes.agents import get_agents

router = APIRouter()

@router.get("/dashboard")
async def dashboard():

    memory = load_memory()
    agents = get_agents()

    return {
        "total_memories": len(memory),
        "total_agents": len(agents),
        "productivity_score": 87,
        "active_agents": len(agents),
        "recent_activity": memory[-5:]
    }