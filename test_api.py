from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="Infosys quarterly financial report"
)

print("OpenAI API is working!")
print("Embedding dimensions:", len(response.data[0].embedding))