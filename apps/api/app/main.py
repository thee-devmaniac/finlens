from fastapi import FastAPI

app = FastAPI(title="FinLens AI API")

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "finlens-ai-api"}