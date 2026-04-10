import urllib.request
import urllib.error
import json

API_KEY = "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"
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

data = {
    "model": "google/gemma-2-2b-it",
    "messages": [{"role": "user", "content": "What is 2+2?"}],
    "max_tokens": 50
}

req = urllib.request.Request(URL, data=json.dumps(data).encode('utf-8'))
req.add_header('Authorization', f'Bearer {API_KEY}')
req.add_header('Content-Type', 'application/json')

with open('api_result.txt', 'w') as f:
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            f.write("SUCCESS\n")
            f.write("Response: " + result['choices'][0]['message']['content'])
    except urllib.error.HTTPError as e:
        f.write(f"HTTP_ERROR: {e.code}\n")
        f.write(e.read().decode('utf-8'))
    except Exception as e:
        f.write(f"ERROR: {str(e)}")
