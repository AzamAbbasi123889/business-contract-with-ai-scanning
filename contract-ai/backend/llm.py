from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key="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"
)

def analyze_contract(query: str, context: str):
    system_prompt = """You are a senior legal analyst AI.
    Analyze contracts carefully and flag risks clearly.
    Always respond in this exact format:
    
    ANSWER: (your direct answer here)
    RISK LEVEL: (Low / Medium / High)
    RECOMMENDATION: (what the user should do)"""

    messages = [
        {"role": "user", "content": f"{system_prompt}\n\nContract Context:\n{context}\n\nQuestion: {query}"}
    ]

    response = client.chat.completions.create(
        model="google/gemma-2-2b-it",
        messages=messages,
        temperature=0.2,
        top_p=0.7,
        max_tokens=1024,
        stream=True
    )

    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            yield chunk.choices[0].delta.content