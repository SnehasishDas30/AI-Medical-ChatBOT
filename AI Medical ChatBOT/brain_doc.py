import os
import base64
from groq import Groq

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY not set")

def encode_image(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode("utf-8")

def analyze_image():
    client = Groq(api_key=GROQ_API_KEY)

    encoded_image = encode_image("acne.jpg")

    messages = [
        {
            "role": "system",
            "content": """
You are an AI medical assistant.
- Do not diagnose.
- Do not prescribe medicine.
- Explain conditions in general terms.
- Provide skincare advice in bullet points.
- Always suggest consulting a dermatologist.
"""
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "I am worried about my facial skin. Please explain what this might be and what I can do."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}"
                    }
                }
            ]
        }
    ]

    response = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=messages
    )

    print(response.choices[0].message.content)

if __name__ == "__main__":
    analyze_image()
