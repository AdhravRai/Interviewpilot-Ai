import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

<<<<<<< Updated upstream
llm=ChatGroq(model="openai/gpt-oss-120b")
=======
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=0
)
>>>>>>> Stashed changes
