import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
from openai import OpenAI

load_dotenv()  # reads the .env file
# token = os.getenv('HF_TOKEN')

# client = OpenAI(
#     provider="hf-inference",
#     api_key=os.getenv("HF_TOKEN")
# )

# result = client.text_generation(
#     "Can you please let us know more details about your ",
#     model="HuggingFaceTB/SmolLM3-3B",
# )
# print(result)
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)
completion = client.chat.completions.create(
    model="MiniMaxAI/MiniMax-M2.1",
    messages=[
        {
            "role": "user",
            "content": "What is the capital of France?"
        }
    ],
)

print(completion.choices[0].message)