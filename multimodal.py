from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

uploaded_file = client.files.upload(file = "matt.jpg") #.jpg, .png, .mp3, .mp4

response = client.models.generate_content(
    model = 'gemini-2.5-flash',
    contents = ["Describe the file.", uploaded_file]
)

print(response.text)