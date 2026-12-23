import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api)

response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Act as a QA Engineer,Generate 10 test cases in json format on E-commerce website and also generate both passed and failed status test cases" \
    "template for test cases are TC_id | REQ_id | Title | Precondition | Steps | Expected result | Actual result | Status")
print(response.text)