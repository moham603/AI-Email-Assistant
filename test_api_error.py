from google import genai

client = genai.Client(api_key="INVALID_API_KEY")

try:
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input="Hello"
    )

    print(response.output_text)

except Exception as e:
    print("Gemini API Error!")
    print("Error Type:", type(e).__name__)
    print("Status Code:", getattr(e, "status_code", "Not available"))
    print("Message:", getattr(e, "message", str(e)))