from google import genai

client = genai.Client(api_key="AIzaSyBNjVrD766oSQPBDDLvnbqEF40_XTF_c74")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Who was the first united state president"
)
print(response.text)