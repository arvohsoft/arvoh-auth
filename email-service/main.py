from fastapi import FastAPI
from dotenv import load_dotenv
import httpx
from pydantic import BaseModel
import os
import uvicorn

load_dotenv()

EMAIL_URL = os.getenv("BREVO_URL")

EMAIL_API_KEY = os.getenv("BREVO_API_KEY", "")

app = FastAPI()


class SenderDetails(BaseModel):
    name: str
    email: str


class ReceiverDetails(BaseModel):
    name: str
    email: str


class EmailSenderService(BaseModel):
    sender: SenderDetails
    receiver: ReceiverDetails
    subject: str
    html_content: str


@app.post("/sample")
async def email_service(body_request: EmailSenderService):

    header = {
        "accept": "application/json",
        "api-key": EMAIL_API_KEY,
        "content-type": "application/json",
    }

    data = {
        "sender": {
            "name": body_request.sender.name,
            "email": body_request.sender.email,
        },
        "to": [
            {"email": body_request.receiver.email, "name": body_request.receiver.name}
        ],
        "subject": body_request.subject,
        "htmlContent": body_request.html_content,
    }

    async with httpx.AsyncClient() as client:
        r = await client.post(url=EMAIL_URL, headers=header, json=data)
        print(r)
        print(r.status_code)
        print(r.json())

    return r.json()


if __name__ == "__main__":
    uvicorn.run(app=app, host="0.0.0.0", port=8001, reload=False)
