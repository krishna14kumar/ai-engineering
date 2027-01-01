import httpx
import os
from dotenv import load_dotenv

client = httpx.Client(timeout=40)

# response = client.get('https://jsonplaceholder.typicode.com/posts');
# print(response);
# print(response.json())


load_dotenv()
GOOGLE_API_KEY= os.getenv("GOOGLE_API_KEY")

response = client.post("https://generativelanguage.googleapis.com/v1beta/interactions", json={
    "model": "gemini-3.5-flash-lite",
    "input": "Tell me a small story i can tell my kid to make him fall asleep"
}, headers={"x-goog-api-key": GOOGLE_API_KEY})

print(response.json())