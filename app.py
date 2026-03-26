from google import genai
from dotenv import load_dotenv

load_dotenv()

# initializing client
client = genai.Client()

# send a prompt

response = client.models.generate_content_stream(
    model = 'gemini-2.5-flash',
    contents= "Why are people so angry?"
)

for stream in response:
    print(stream.text)