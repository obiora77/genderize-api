from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import httpx

app = FastAPI()

app.add_middleware(
   CORSMiddleware,
   allow_origins=["*"],
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers=["*"],
)

@app.get("/api/classify")
async def classify_name(name: str = Query(..., description="The name to classify")):
    if not name or not isinstance(name, str):
        raise HTTPException(status_code=422, detail="name is not a string")
    
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get("https://api.genderize.io/", params={"name": name})
            response.raise_for_status()
            data = response.json()

        gender = data.get("gender")
        probability = data.get("probability")
        count = data.get("count")

        if gender is None or count == 0:
            return JSONResponse(
                status_code=200,
                content={
                    "status": "error",
                    "message": "No prediction available for the given name",        
                }
            )
        
        sample_size = count
        is_confident = float(probability) >= 0.7 and sample_size >= 100
        processed_at = datetime.utcnow().isoformat() + "Z"

        return {
            "status": "success",
            "data": {
                "name": name,
                "gender": gender,
                "probability": float(probability),
                "sample_size": sample_size,
                "is_confident": is_confident,
                "processed_at": processed_at
            }
        }
    except httpx.RequestError as e:
        return JSONResponse(status_code=502, content={"status": "error", "message": f"External API request failed: {str(e)}"})
    
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": f"An unexpected error occurred: {str(e)}"})