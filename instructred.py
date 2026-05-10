from google import genai
from google.genai import types

client=genai.Client()

prompt=input("user:")
res=client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        system_instruction="dont't tell about cricket and answer any question in 100 to 120 words only",
        temperature=0.7
    )
)

print("AI:")
print(res.text) 