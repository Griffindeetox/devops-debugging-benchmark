from fastapi import FastAPI
from service import build_summary, write_summary_report

app = FastAPI()


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "deployment-summary-api",
    }


@app.get("/summary")
def summary():
    data = build_summary()
    write_summary_report(data)
    return data
