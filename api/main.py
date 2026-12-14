from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from agents import Agent, Runner
from api.tools.instructions import instructions
import logging

app = FastAPI()

logger = logging.getLogger(__name__)

class MessageRequest(BaseModel):
    question: str
    history: list[dict[str, object]] = Field(default_factory=list)

@app.post("/api/message")
async def send_message(payload: MessageRequest) -> JSONResponse:
    question = payload.question
    history = payload.history

    agent = Agent(
        name="Declan\'s resume agent",
        instructions=instructions,
        model="gpt-4o-mini",
    )

    try:
        result = await Runner.run(
            agent,
            input=[
                *payload.history,
                {"role": "user", "content": payload.question},
            ],
        )
        return {
            "response": result.final_output,
            "history": result.to_input_list(),
        }
    except Exception:
        logger.exception("Failed to generate response from resume agent")
        return JSONResponse(
            status_code=500,
            content={"error": "Failed to generate response from resume agent"},
        )

