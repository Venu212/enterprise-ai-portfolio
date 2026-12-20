from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Architect Portfolio API"}

@app.get("/health")
def health():
    return {"status": "OK"}
