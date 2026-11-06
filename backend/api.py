# PROJECT ATLAS
# FastAPI Backend

from fastapi import FastAPI

app = FastAPI(
    title="PROJECT ATLAS",
    description="AI Automation System",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "PROJECT ATLAS",
        "status": "running",
        "version": "1.0"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/agents")
def agents():
    return {
        "agents": [
            "Trend Research Agent",
            "Research Agent",
            "Video Creation Agent",
            "Website Builder Agent",
            "App Builder Agent",
            "Analytics Agent"
        ]
    }

@app.get("/script")
def generate_script():
    return {
        "status": "success",
        "title": "भारत के 3 रोचक तथ्य",
        "script": "क्या आप जानते हैं? भारत में कई ऐसी रोचक जगहें हैं जिनका इतिहास बेहद अनोखा है। हर जगह की अपनी एक कहानी है।"
    }
