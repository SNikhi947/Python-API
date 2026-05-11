from google import genai
from google.genai import types

client=genai.Client()

grounding_tool=types.Tool(
    google_search=types.GoogleSearch()
)

res=client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="what is the points table of ipl 2026 now give me in table",
    config=types.GenerateContentConfig(
	tools=[grounding_tool]
	)
)

print(res.text)