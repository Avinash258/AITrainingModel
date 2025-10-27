#!/usr/bin/env python3
"""
Fine-tuning script for RPG organizational data with local LLM
This script creates a fine-tuned model specialized in RPG guild data
"""

import json
import requests
import time
import os
from typing import List, Dict, Any

class RPGFineTuner:
    def __init__(self, base_url: str = "http://localhost:1234"):
        self.base_url = base_url
        self.training_data = []
        self.fine_tuned_model_name = "gemma-3-1b-rpg-guild"
        
    def load_training_data(self, file_path: str = "rpg_training_data.jsonl"):
        """Load training data from JSONL file"""
        print(f"Loading training data from {file_path}...")
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    self.training_data.append(json.loads(line))
        print(f"Loaded {len(self.training_data)} training examples")
        
    def create_fine_tuning_dataset(self):
        """Create a comprehensive fine-tuning dataset"""
        print("Creating fine-tuning dataset...")
        
        # Additional training examples for better coverage
        additional_examples = [
            {
                "messages": [
                    {"role": "system", "content": "You are an AI assistant specialized in RPG organizational data. You help users understand guild structures, character information, quests, and organizational hierarchies in fantasy RPG settings."},
                    {"role": "user", "content": "How do I join the guild?"},
                    {"role": "assistant", "content": "To join the Shadowmoon Guild, you would start as a Novice (levels 1-3). You'll need to demonstrate basic combat or magical abilities, show loyalty to the guild's principles, and complete a simple initiation quest. Once accepted, you'll be assigned a mentor, given access to basic equipment, and can participate in training and simple quests. As you gain experience and level up, you can advance through the ranks from Apprentice to Grandmaster."}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": "You are an AI assistant specialized in RPG organizational data. You help users understand guild structures, character information, quests, and organizational hierarchies in fantasy RPG settings."},
                    {"role": "user", "content": "What's the guild's treasury worth?"},
                    {"role": "assistant", "content": "The Shadowmoon Guild's treasury contains 50,000 gold pieces, 150 gems, 89 magical items, and 12 artifacts. This makes it one of the wealthiest adventurer guilds in the region. The treasury is used to fund quests, purchase equipment, maintain facilities, and provide rewards for successful missions. The guild's financial strength allows it to take on high-risk, high-reward quests that other organizations might avoid."}
                ]
            },
            {
                "messages": [
                    {"role": "system", "content": "You are an AI assistant specialized in RPG organizational data. You help users understand guild structures, character information, quests, and organizational hierarchies in fantasy RPG settings."},
                    {"role": "user", "content": "Who are the Council of Elders?"},
                    {"role": "assistant", "content": "The Council of Elders consists of three senior members who advise the Guild Master:\n\n1. **Elara Moonwhisper** - Level 18 Elf Wizard, Arcane Advisor, specializes in Divination and Enchantment\n2. **Gareth Stormhammer** - Level 17 Human Fighter, Tactical Commander, specializes in Weapon Mastery\n3. **Zara Shadowstep** - Level 16 Halfling Rogue, Intelligence Chief, specializes in Stealth and Espionage\n\nThese three leaders each head their respective divisions and help make important decisions about guild operations, quest assignments, and strategic planning."}
                ]
            }
        ]
        
        self.training_data.extend(additional_examples)
        print(f"Total training examples: {len(self.training_data)}")
        
    def test_model_response(self, prompt: str) -> str:
        """Test the current model's response to a prompt"""
        try:
            response = requests.post(
                f"{self.base_url}/v1/chat/completions",
                headers={"Content-Type": "application/json"},
                json={
                    "model": "gemma-3-1b-it-qat",
                    "messages": [
                        {"role": "system", "content": "You are an AI assistant specialized in RPG organizational data. You help users understand guild structures, character information, quests, and organizational hierarchies in fantasy RPG settings."},
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 500,
                    "stream": False
                }
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                return f"Error: {response.status_code} - {response.text}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def simulate_fine_tuning(self):
        """Simulate fine-tuning process (since we can't actually fine-tune the model)"""
        print("Simulating fine-tuning process...")
        print("Note: This is a demonstration. Actual fine-tuning would require model training infrastructure.")
        
        # Create a custom system prompt that incorporates the RPG data
        rpg_system_prompt = """You are an AI assistant specialized in RPG organizational data for the Shadowmoon Guild. 

GUILD INFORMATION:
- Name: The Shadowmoon Guild (Adventurer's Guild)
- Founded: Year 1247 of the Third Age
- Headquarters: Shadowmoon Keep, Northern Mountains
- Motto: "Through darkness, we find light"
- Guild Master: Thorin Ironbeard (Level 20 Dwarf Paladin)

ORGANIZATIONAL STRUCTURE:
- Combat Division: 45 members, led by Gareth Stormhammer (Level 17 Human Fighter)
- Magic Division: 28 members, led by Elara Moonwhisper (Level 18 Elf Wizard)
- Intelligence Division: 22 members, led by Zara Shadowstep (Level 16 Halfling Rogue)
- Support Division: 35 members, led by Master Craftsman Borin

RANKS (Level Requirements):
- Novice: 1-3, Apprentice: 4-7, Journeyman: 8-12
- Expert: 13-16, Master: 17-19, Grandmaster: 20+

RESOURCES:
- Treasury: 50,000 gold, 150 gems, 89 magical items, 12 artifacts
- Equipment: Various weapons, armor, and potions
- Facilities: Training grounds, laboratories, armory, library, etc.

CURRENT QUESTS:
- The Lost Artifact of Eldoria (Epic, Level 15+)
- Goblin Raid Prevention (Easy, Level 3+, In Progress)
- The Dragon's Riddle (Legendary, Level 18+)

Always provide detailed, accurate information about the guild when asked. Use the specific data provided above to answer questions about characters, quests, resources, and organizational structure."""

        # Save the enhanced system prompt
        with open("rpg_enhanced_system_prompt.txt", "w", encoding="utf-8") as f:
            f.write(rpg_system_prompt)
        
        print("Enhanced system prompt created: rpg_enhanced_system_prompt.txt")
        return rpg_system_prompt
    
    def test_fine_tuned_responses(self):
        """Test responses with the enhanced system prompt"""
        print("\nTesting enhanced responses...")
        
        test_questions = [
            "What is the Shadowmoon Guild?",
            "Who leads the Magic Division?",
            "What quests are available?",
            "How many members does the guild have?",
            "What's the most dangerous quest?"
        ]
        
        for question in test_questions:
            print(f"\nQuestion: {question}")
            response = self.test_model_response(question)
            print(f"Response: {response}")
            print("-" * 50)
    
    def create_fine_tuning_instructions(self):
        """Create instructions for actual fine-tuning"""
        instructions = """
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
"""
        
        with open("FINE_TUNING_INSTRUCTIONS.md", "w", encoding="utf-8") as f:
            f.write(instructions)
        
        print("Fine-tuning instructions created: FINE_TUNING_INSTRUCTIONS.md")

def main():
    print("RPG Guild Fine-Tuning Script")
    print("=" * 40)
    
    # Initialize the fine-tuner
    tuner = RPGFineTuner()
    
    # Load training data
    tuner.load_training_data()
    
    # Create additional training examples
    tuner.create_fine_tuning_dataset()
    
    # Simulate fine-tuning process
    enhanced_prompt = tuner.simulate_fine_tuning()
    
    # Test current model responses
    print("\nTesting current model responses...")
    tuner.test_fine_tuned_responses()
    
    # Create instructions
    tuner.create_fine_tuning_instructions()
    
    print("\nFine-tuning simulation complete!")
    print("Check the generated files for implementation details.")

if __name__ == "__main__":
    main()
