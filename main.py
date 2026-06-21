from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Autoriser React (très important)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173/"],  # React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exemple de données (comme une "mini base")
questions = [
    {
        "id": 1,
        "question": "Quelle est la capitale de la France ?",
        "answer": "Paris"
    },
    {
        "id": 2,
        "question": "2 + 2 ?",
        "answer": "4"
    }
]

# Route API
@app.get("/questions")
def get_questions():
    return questions