from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import UserMessage
from azure.core.credentials import AzureKeyCredential
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("GITHUB_TOKEN")

client = ChatCompletionsClient(
    endpoint="https://models.inference.ai.azure.com",
    credential=AzureKeyCredential(token),
)

def get_4o_completion(prompt):
    response = client.complete(
        messages=[UserMessage(content=prompt)],
        model="gpt-4o", 
        temperature=0,
        max_tokens=2048,
    )
    return response.choices[0].message.content
text = f"""
Amichai Buskila is a software engineer with a passion for building innovative solutions. 
He has experience in various programming languages and frameworks,
and enjoys working on projects that challenge him to learn and grow. 
Amichai is dedicated to creating high-quality software that 
meets the needs of users and businesses alike.
He lived in israel and 16 years old, and he is looking for a job in the software engineering field.
"""


prompt = f"""
Your task is to perform the following actions: 
1. summarize the following text: {text} in 2-3 sentences.
"""


try:
    response = get_4o_completion(prompt)

    print(response)
except Exception as e:
    print(f"Error occurred: {e}")

