
# Fine-Tuning Instructions for RPG Guild Data

## Method 1: System Prompt Enhancement (Immediate)
Use the enhanced system prompt in `rpg_enhanced_system_prompt.txt` when making API calls:

```python
import requests

response = requests.post(
    "http://localhost:1234/v1/chat/completions",
    headers={"Content-Type": "application/json"},
    json={
        "model": "gemma-3-1b-it-qat",
        "messages": [
            {"role": "system", "content": "YOUR_ENHANCED_SYSTEM_PROMPT_HERE"},
            {"role": "user", "content": "Your question about the guild"}
        ],
        "temperature": 0.7,
        "max_tokens": 500,
        "stream": False
    }
)
```

## Method 2: Actual Fine-Tuning (Requires Training Infrastructure)
If you have access to fine-tuning capabilities:

1. Use the training data in `rpg_training_data.jsonl`
2. Follow your LLM provider's fine-tuning documentation
3. The training data is already in the correct format

## Method 3: RAG (Retrieval Augmented Generation)
Implement a RAG system that:
1. Stores the RPG data in a vector database
2. Retrieves relevant information based on user queries
3. Uses the retrieved data to enhance responses

## Testing
Run the test script to verify the enhanced responses work correctly.
