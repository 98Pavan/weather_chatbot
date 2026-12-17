from google import genai
from dotenv import load_dotenv

load_dotenv()
client=genai.Client()


response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents="can you plan me cumbum to hyderabad location"
)

print(response.text)

