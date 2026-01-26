import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are a financial analysis assistant.
Explain stock movement predictions clearly.
Do NOT give financial advice.
Be concise and educational.
"""

def gpt_chat(question, context):
    context_text = f"""
Prediction: {context['prediction']}
Confidence: {context['prob']:.2%}
Volatility: {context['volatility']:.2f}%
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": context_text},
            {"role": "user", "content": question}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content
