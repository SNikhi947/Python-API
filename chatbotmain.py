from google import genai
client=genai.Client()
chat=client.chats.create(model="gemini-2.5-flash")
print("----------------------------ChatBot example--------------------------------")
userinput=input("User:")

while userinput !="endchat":
    res=chat.send_message(userinput)
    print("ChatBot:",res.text)
    userinput =input("User:")

