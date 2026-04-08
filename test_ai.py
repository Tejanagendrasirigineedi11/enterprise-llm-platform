from transformers import pipeline

print("Loading model... (first run takes 1-2 minutes)")

generator = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
)

prompt = "Explain IBM Cloud in simple terms."

output = generator(prompt, max_new_tokens=100)

print("\nAI RESPONSE:\n")
print(output[0]["generated_text"])