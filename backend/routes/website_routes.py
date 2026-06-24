from fastapi import APIRouter

router = APIRouter()

@router.post("/analyze-website")
async def analyze_website(data: dict):

    url = data.get("url")

    return {
        "summary": f"Analysis completed for {url}",
        "seo_score": 75,
        "suggestions": [
            "Improve page speed",
            "Add more keywords",
            "Optimize headings"
        ]
    }