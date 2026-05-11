from google import genai
from google.genai import types
client=genai.Client()
chat=[]

print("-----------------------------------------Chat Bot EX -----------------------------------------------")
userinput=input("User:")
while userinput !="endchat":
    chat.append("User:"+userinput)
    res=client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=chat,
        config=types.GenerateContentConfig(
            system_instruction="answer the question is sweet and shot give back the answer in 2 to 3 lines only if the question deserver more give the answer ",
            temperature=0.8
        )
    )
    chat.append("ChatBot:"+res.text)
    print("ChatBot:",res.text)
    userinput=input("User:")
    if userinput == "endchat":
        print("chat ended")
    

print(chat)
with open("chatbotmemory.txt","w") as file:
    file.write("\n".join(chat))