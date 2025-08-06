import os
import openai

# Load the OpenAI API key from the .env variable
api_key = os.getenv("OPENAI_API_KEY")
openai.api_key = api_key

def spin_chapter(text):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that rewrites book chapters in a more engaging and modern tone."},
                {"role": "user", "content": f"Please rewrite the following chapter:\n\n{text}"}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Error generating AI rewrite: {e}"
