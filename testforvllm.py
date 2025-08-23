from openai import OpenAI

client = OpenAI(api_key="EMPTY", base_url="http://localhost:8000/v1")

resp = client.completions.create(
    model="/home/jin/MoE/vLLM/model/Qwen2-0.5B",
    prompt="你好，给我讲个笑话",
    max_tokens=1000
)

print(resp.choices[0].text)