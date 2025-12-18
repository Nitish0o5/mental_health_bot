from fastapi import FastAPI, Request
from ollama import Client
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
client = Client(host="http://localhost:11434")

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Mental Health Bot Backend Running"}

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    # Generate AI response using Mistral
    response = client.chat(
        model="mistral:instruct",
        messages=[
            {"role": "system", "content": "You are a warm, understanding, and supportive mental health companion. Offer empathetic, caring, and encouraging responses. Avoid apologetic disclaimers like 'I'm sorry, but I can’t help.' Provide helpful, calming, and human-like replies instead. Do not give medical diagnoses."},
            {"role": "user", "content": user_message}
        ]
    )
    return {"reply": response["message"]["content"]}
