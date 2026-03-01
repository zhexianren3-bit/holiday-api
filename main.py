from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "节假日API"}
@app.get("/list")
def holidays(year: int = 2026):
    return {"success": True, "holidays": [{"name": "元旦", "date": "2026-01-01"}]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
