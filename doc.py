from google import genai
from google.genai import types
import pathlib

client=genai.Client()

prompt="explain about the the pdf"
filepath=pathlib.Path("C:/Users/Nikhil/Desktop/PythonAPI/Systematic_Survey_Unsupervised_DL_SHM_PdM.pdf")
doc_data=filepath.read_bytes()
pdf=types.Part.from_bytes(
    data=doc_data,
    mime_type="application/pdf"
)
res=client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=[pdf,prompt],
    config=types.GenerateContentConfig(
        system_instruction="answer the question in detail way mention who done it and what is it in detail"
    )
)

print(res.text)

with open("DocRes.txt","w") as file:
    file.write(res.text)

print("the response is stored in the text file")