from utils.prompt_templates import COMPLEXITY_PROMPT
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_complexity(code):
    prompt = COMPLEXITY_PROMPT.format(code=code)
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )
    return response.choices[0].message.content.strip()