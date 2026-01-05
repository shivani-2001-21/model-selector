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
  "other options": [
    {{
      "model": "<model name>",
      "use_when": "<specific scenario>"
    }}
  ]
}}
"""
