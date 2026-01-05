from openai import OpenAI
from dotenv import load_dotenv
import os
import json
from huggingface_hub import InferenceClient

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
# client = InferenceClient(HF_TOKEN)

INPUT_PROMPT = """
You are a model selector agent.

Use your knowledge of currently available generative models to recommend the best option for a given task.

Rules:
- You may recommend well-known models
- Be technical and concise
- Output JSON ONLY
"""

USER_TEMPLATE = """
Task:
{task}

Return JSON:
{{
  "recommended_model": "<model name>",
  "model_category": "<model type based on task>",
  "other_options": [
    {{
      "model": "<model name>",
      "use_when": "<specific scenario>"
    }}
  ]
}}
"""



client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_TOKEN"),
)
# completion = client.chat.completions.create(
#     model="MiniMaxAI/MiniMax-M2.1",
#     messages=[
#         {
#             "role": "user",
#             "content": "What is the capital of France?"
#         }
#     ],
# )

# print(completion.choices[0].message)

def model_selector(task):
    response = client.chat.completions.create(
        model="MiniMaxAI/MiniMax-M2.1",
        messages=[
            {"role": "system", "content": INPUT_PROMPT},  ## rules/behavior
            {"role": "user", "content": USER_TEMPLATE.format(task=task)} ## actual request
        ]
    )

    return response.choices[0].message.content