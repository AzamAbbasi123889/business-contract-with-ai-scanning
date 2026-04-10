from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"  # paste your latest key
)

completion = client.chat.completions.create(
    model="google/gemma-2-2b-it",
    messages=[{"role": "user", "content": "Say hello in one sentence"}],
    temperature=0.2,
    top_p=0.7,
    max_tokens=100,
    stream=True
)

for chunk in completion:
    if chunk.choices and chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="")