import sys
import time
from openai import OpenAI

API_KEY = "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"
BASE_URL = "https://integrate.api.nvidia.com/v1"

client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY
)

def test_inference(prompt: str, log_file):
    msg = f"\n--- Testing Prompt: '{prompt}' ---\n"
    print(msg, end='')
    log_file.write(msg)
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
        msg2 = "Success! Response:\n" + response.choices[0].message.content + "\n"
        print(msg2, end='')
        log_file.write(msg2)
        return True
    except Exception as e:
        msg2 = f"Error: {e}\n"
        print(msg2, end='')
        log_file.write(msg2)
        return False

if __name__ == "__main__":
    with open("nvidia_test_log.txt", "w") as f:
        msg = "Testing NVIDIA API Key...\n"
        print(msg, end='')
        f.write(msg)
        
        success_count = 0
        prompts = [
            "Say 'Hello, World!'",
            "What is 2 + 2?",
            "Name a popular color."
        ]
        
        for p in prompts:
            if test_inference(p, f):
                success_count += 1
            time.sleep(1) # Sleep to avoid rate limits if any
            
        msg = f"\nTest Summary: {success_count}/{len(prompts)} successful.\n"
        print(msg, end='')
        f.write(msg)
        
        if success_count == len(prompts):
            print("API Key is working perfectly!")
            f.write("API Key is working perfectly!\n")
            sys.exit(0)
        else:
            print("API Key test failed!")
            f.write("API Key test failed!\n")
            sys.exit(1)
