from app.config import settings
from app.db import init
from app.services.llm import respond

output = respond("You are helpful assistent","what is the capital of france?")
print(output)