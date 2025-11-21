from utils.prompt_templates import OPTIMIZE_PROMPT
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def suggest_optimizations(code):
    prompt = OPTIMIZE_PROMPT.format(code=code)
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )
    return response.choices[0].message.content.strip()