
import os

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def classify_question(question):

    prompt = f"""
    You are an intent classifier for a company HR assistant.

    Identify the employee's question and return ONLY
    one of these three labels:

    LEAVE_BALANCE
    LEAVE_HISTORY
    OTHER

    Rules:
    - Questions about available or remaining leave:
      LEAVE_BALANCE
    - Questions about previous leave applications,
      application dates or request status:
      LEAVE_HISTORY
    - Everything else:
      OTHER

    Employee question: {question}

    Return only the label.
    """

    response = client.responses.create(
        model="gpt-5.5",
        input=prompt
    )

    return response.output_text.strip().upper()
