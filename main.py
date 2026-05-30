from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

events = []

class Telemetry(BaseModel):
    device_id: str
    kind: str
    value: str

@app.post("/telemetry")
def telemetry(t: Telemetry):

    event = {
        "ts": datetime.now(timezone.utc).isoformat(),
        **t.model_dump(),
    }

    events.append(event)

    print("\nNEW EVENT:")
    print(event)

    return {
        "ok": True,
        "stored": event
    }

@app.get("/events")
def get_events():
    return events
