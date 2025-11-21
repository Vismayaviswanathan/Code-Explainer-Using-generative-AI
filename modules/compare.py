from utils.prompt_templates import COMPARE_PROMPT
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def compare_codes(code1, code2):
    prompt = COMPARE_PROMPT.format(code1=code1, code2=code2)
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )
    return response.choices[0].message.content.strip()