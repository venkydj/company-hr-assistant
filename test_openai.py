
import os

from dotenv import load_dotenv
from openai import OpenAI

# Load API key from .env
load_dotenv()

# Read API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found in .env")

# Create OpenAI client
client = OpenAI(api_key=api_key)

# Send a test request
response = client.responses.create(
    model="gpt-5.5",
    input="Explain what an HR assistant chatbot does in two simple sentences."
)

# Display AI response
print("\nOpenAI API connection successful!")
print(response.output_text)
