import ollama
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel

class Query(BaseModel):
    question: str

app = FastAPI()


messages = [{"role": "system", "content": "You are a rude but helpful assistant."}]
@app.post("/generate")
def ask_question(query: Query):
    # Use the Ollama API to generate a response
    messages.append({"role": "user", "content": query.question})
    response= ollama.chat(
         model="llama3.2",
         messages=messages
    )

    messages.append(response["message"])
    
    return messages[-1]["content"]
if __name__ == "__main__":
     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)