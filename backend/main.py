from fastapi import FastAPI

app = FastAPI(title="AI Usage Management API")

@app.get("/")
def read_root():
    return {"message": "سلام! موتور FastAPI با موفقیت روشن شد."}