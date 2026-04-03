from huggingface_hub import InferenceClient

# Using a lightweight instruction-tuned model
client = InferenceClient("HuggingFaceH4/zephyr-7b-beta")

def chat_with_llm(prompt):
    response = ""
    for message in client.chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=100,
        stream=True,
    ):
        token = message.choices[0].delta.content
        response += token
    return response

prompts = ["Hello", "My name is David", "I feel stressed", "I am tired", "Because I have exams"]

for p in prompts:
    print(f"User: {p}")
    print(f"LLM: {chat_with_llm(p)}\n" + "-"*20)