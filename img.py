from google import genai
from google.genai import types
from PIL import Image

client=genai.Client()
img=Image.open("C:/Users/Nikhil/Desktop/PythonAPI/Miles-Morales.jpg")

res=client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[img,"tell me about this image in detail in 1000 words?"]
)

print("AI:")
print(res.text)