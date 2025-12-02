
import os
from langfuse import get_client
from langfuse import observe
from openai import OpenAI

os.environ["LANGFUSE_PUBLIC_KEY"] = "LANGFUSE_PUBLIC_KEY"
os.environ["LANGFUSE_SECRET_KEY"] = "LANGFUSE_SECRET"
os.environ["LANGFUSE_BASE_URL"] = "http://localhost:3000" # Or your self-hosted URL
os.environ["OPENAI_API_KEY"] = "OPENAI_API_KEY" # Your LLM API key

client = OpenAI() 

langfuse = get_client()

if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")
    
    #client = OpenAI()


@observe()
def generate_response(prompt: str):
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content

# Example usage
response = generate_response("Explain how the value of pi is calculated?")
print(f"AI Response: {response}")