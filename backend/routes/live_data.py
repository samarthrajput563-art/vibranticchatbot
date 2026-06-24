from fastapi import APIRouter

router = APIRouter()

@router.get("/live-data")
async def live_data():

    return {
        "weather": {
            "temp": 28,
            "condition": "Sunny"
        },
        "news": [
            {
                "title": "AI adoption rises globally"
            }
        ],
        "market": {
            "btc": 68142
        }
    }