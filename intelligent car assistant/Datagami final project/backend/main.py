from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import base64
import httpx

app = FastAPI(title="Car AI Project")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImageRequest(BaseModel):
    prompt: str

class AgentRequest(BaseModel):
    car_name: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/generate-image")
async def generate_image(req: ImageRequest):
    try:
        prompt = f"Photorealistic sports car: {req.prompt}"
        url = f"https://image.pollinations.ai/prompt/{prompt}"

        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.get(url)

        img = base64.b64encode(r.content).decode()

        return {
            "image_base64": img,
            "content_type": "image/jpeg"
        }

    except:
        raise HTTPException(status_code=500, detail="Image failed")

@app.post("/car-agent")
async def car_agent(req: AgentRequest):
    try:
        prompt = f"""
Give full details of {req.car_name}

Include:
- Engine
- Power
- Torque
- Mileage
- Top speed
- Features
- Price
- Pros & Cons
"""

        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                "http://ollama:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                }
            )

        data = response.json()

        return {
            "car": req.car_name,
            "result": data["response"]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))