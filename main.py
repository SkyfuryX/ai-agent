import os, sys
from dotenv import load_dotenv
from google import genai


def main():
    
    if len(sys.argv) < 2:
        sys.exit(1)
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=sys.argv[1]
        )
    
    if "--verbose" in sys.argv:    
        print(response.text,f"\nUser prompt: {sys.argv[1]}",f"\nPrompt tokens: {response.usage_metadata.prompt_token_count}",f"\nResponse tokens: {response.usage_metadata.candidates_token_count}")
    else:
        print(response.text)



if __name__ == "__main__":
    main()




