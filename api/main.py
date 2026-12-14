from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

app = FastAPI()

class MessageRequest(BaseModel):
    question: str
    history: list[dict[str, object]] = Field(default_factory=list)

@app.post("/api/message")
async def send_message(payload: MessageRequest) -> JSONResponse:
    question = payload.question
    history = payload.history

    return {"question": question, "history": history}

