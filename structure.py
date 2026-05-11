from google import genai
from pydantic import BaseModel

client=genai.Client()

class Cricketers(BaseModel):
    name:str
    details:list[str]

prompt="list some of the best indian cricketers present and some details about them"

res=client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt,
    config={
        "response_mime_type":"application/json",
        "response_schema":list[Cricketers]
    }
)

print(res.text)

with open("StructuredResponse.txt","w") as file:
    file.write(res.text)

print("response is stored in txt file")