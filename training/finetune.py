from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments
from datasets import load_dataset
from peft import LoraConfig, get_peft_model

model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

tokenizer = AutoTokenizer.from_pretrained(model_name)
<<<<<<< HEAD
tokenizer.pad_token = tokenizer.eos_token

=======
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
model = AutoModelForCausalLM.from_pretrained(model_name)

dataset = load_dataset("Abirate/english_quotes")["train"].select(range(500))

def tokenize(x):
<<<<<<< HEAD
    result = tokenizer(
        x["quote"],
        truncation=True,
        padding="max_length",
        max_length=128
    )
    result["labels"] = result["input_ids"].copy()
    return result

dataset = dataset.map(tokenize, batched=True)
dataset = dataset.remove_columns(["quote", "author", "tags"])

lora = LoraConfig(r=8, lora_alpha=32, target_modules=["q_proj", "v_proj"])
=======
    return tokenizer(x["quote"], truncation=True, padding="max_length")

dataset = dataset.map(tokenize, batched=True)

lora = LoraConfig(r=8, lora_alpha=32, target_modules=["q_proj","v_proj"])
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
model = get_peft_model(model, lora)

args = TrainingArguments(
    output_dir="finetuned-model",
    per_device_train_batch_size=2,
    num_train_epochs=1,
    logging_steps=10,
<<<<<<< HEAD
    save_strategy="epoch",
    fp16=False,
)

trainer = Trainer(model=model, args=args, train_dataset=dataset)
trainer.train()

model.save_pretrained("finetuned-model")
tokenizer.save_pretrained("finetuned-model")
print("Fine-tuning complete! Model saved to finetuned-model/")
=======
)

trainer = Trainer(model=model, args=args, train_dataset=dataset)
trainer.train()
>>>>>>> c56bc468bffac61b560bdb9ff89c97d9dde99892
