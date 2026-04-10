import sys
import time
from openai import OpenAI

API_KEY = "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"
BASE_URL = "https://integrate.api.nvidia.com/v1"

client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY
)

def test_inference(prompt: str):
    print(f"\n--- Testing Prompt: '{prompt}' ---")
    try:
        response = client.chat.completions.create(
            model="google/gemma-2-2b-it",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            top_p=0.7,
            max_tokens=64,
        )
        print("Success! Response:")
        print(response.choices[0].message.content)
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing NVIDIA API Key...")
    success_count = 0
    prompts = [
        "Say 'Hello, World!'",
        "What is 2 + 2?",
        "Name a popular color."
    ]
    
    for p in prompts:
        if test_inference(p):
            success_count += 1
        time.sleep(1) # Sleep to avoid rate limits if any
        
    print(f"\nTest Summary: {success_count}/{len(prompts)} successful.")
    if success_count == len(prompts):
        print("API Key is working perfectly!")
        sys.exit(0)
    else:
        print("API Key test failed!")
        sys.exit(1)
