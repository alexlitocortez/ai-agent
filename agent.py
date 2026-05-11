from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def vehicle_agent(message: str):
    prompt = f"""
    Extract the vehicle ID and status from this message.

    Message:
    {message}

    Return JSON only:
    {{
      "vehicle_id": "",
      "status": ""
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        message=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content