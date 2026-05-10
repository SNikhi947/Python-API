from google import genai

client=genai.Client()

prompt=input("Enter yr question:")

res=client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents=prompt
)

print("answer:")
print("------------------------------------\n")
print(res.text)