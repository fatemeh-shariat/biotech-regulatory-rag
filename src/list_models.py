import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

model_ids = sorted(model.id for model in client.models.list())

for model_id in model_ids:
    if model_id.startswith("gpt"):
        print(model_id)
