import os

from openai import OpenAI


api_key = os.environ.get("WOOFAPI_API_KEY")
model = os.environ.get("WOOFAPI_MODEL")
base_url = os.environ.get("WOOFAPI_BASE_URL", "https://api.woofapi.com/v1")

if not api_key:
    raise SystemExit("Set WOOFAPI_API_KEY before running this example.")
if not model:
    raise SystemExit("Set WOOFAPI_MODEL to a model available in your account.")

client = OpenAI(api_key=api_key, base_url=base_url)
response = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "Reply with: WoofAPI connection OK"}],
)

print(response.choices[0].message.content)

