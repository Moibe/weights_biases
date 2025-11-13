import bridges
import os
import weave
from openai import OpenAI

os.environ['WANDB_API_KEY'] = bridges.weave
weave.init('moibe-org/intro-example') # 🐝

@weave.op() # 🐝 Decorator to track requests
def create_completion(message: str) -> str:
    client = OpenAI(api_key=bridges.ak)
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ],
    )
    return response.choices[0].message.content

message = "Tell me a joke."
create_completion(message)