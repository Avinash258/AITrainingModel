# RPG Guild Fine-Tuning Project

This project demonstrates how to fine-tune a local LLM (Large Language Model) with RPG organizational data. The system creates a specialized AI assistant that can answer questions about fantasy guild structures, characters, quests, and organizational hierarchies.

## 🎯 Project Overview

The project creates a comprehensive RPG organizational dataset for "The Shadowmoon Guild" - a fantasy adventurer's guild with detailed character information, quests, resources, and hierarchical structures. The LLM is then enhanced with this data to provide accurate, contextual responses about the guild.

## 📁 Project Structure

```
AviChartBot/
├── rpg_organization_data.json      # Complete RPG guild dataset
├── rpg_training_data.jsonl         # Training data in JSONL format
├── fine_tune_rpg.py               # Fine-tuning script
├── test_rpg_model.py              # Test script for enhanced responses
├── rpg_enhanced_system_prompt.txt  # Enhanced system prompt
├── FINE_TUNING_INSTRUCTIONS.md    # Detailed fine-tuning instructions
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Local LLM running on `http://localhost:1234`
- Required Python packages: `requests`, `json`

### Installation
1. Clone or download this project
2. Ensure your local LLM is running on port 1234
3. Install required dependencies:
   ```bash
   pip install requests
   ```

### Running the Fine-Tuning Process
```bash
python fine_tune_rpg.py
```

### Testing the Enhanced Model
```bash
python test_rpg_model.py
```

## 📊 Dataset Overview

### The Shadowmoon Guild
- **Type**: Adventurer's Guild
- **Founded**: Year 1247 of the Third Age
- **Headquarters**: Shadowmoon Keep, Northern Mountains
- **Motto**: "Through darkness, we find light"
- **Total Members**: 130+ across all divisions

### Organizational Structure
- **Guild Master**: Thorin Ironbeard (Level 20 Dwarf Paladin)
- **Council of Elders**: 3 senior advisors
- **4 Main Divisions**:
  - Combat Division (45 members)
  - Magic Division (28 members)
  - Intelligence Division (22 members)
  - Support Division (35 members)

### Ranks System
1. **Novice** (Levels 1-3)
2. **Apprentice** (Levels 4-7)
3. **Journeyman** (Levels 8-12)
4. **Expert** (Levels 13-16)
5. **Master** (Levels 17-19)
6. **Grandmaster** (Level 20+)

### Resources
- **Treasury**: 50,000 gold, 150 gems, 89 magical items, 12 artifacts
- **Equipment**: Various weapons, armor, and potions
- **Facilities**: Training grounds, laboratories, armory, library, etc.

### Current Quests
1. **The Lost Artifact of Eldoria** (Epic, Level 15+)
2. **Goblin Raid Prevention** (Easy, Level 3+, In Progress)
3. **The Dragon's Riddle** (Legendary, Level 18+)

## 🔧 Fine-Tuning Methods

### Method 1: Enhanced System Prompt (Immediate)
The simplest approach uses an enhanced system prompt that includes all RPG data:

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

### Method 2: Actual Fine-Tuning
For true fine-tuning, use the training data in `rpg_training_data.jsonl` with your LLM provider's fine-tuning API.

### Method 3: RAG (Retrieval Augmented Generation)
Implement a RAG system that:
1. Stores RPG data in a vector database
2. Retrieves relevant information based on queries
3. Uses retrieved data to enhance responses

## 📝 Training Data Format

The training data follows the standard chat completion format:

```json
{
  "messages": [
    {
      "role": "system",
      "content": "You are an AI assistant specialized in RPG organizational data..."
    },
    {
      "role": "user", 
      "content": "What is the Shadowmoon Guild?"
    },
    {
      "role": "assistant",
      "content": "The Shadowmoon Guild is an Adventurer's Guild founded in Year 1247..."
    }
  ]
}
```

## 🧪 Testing Results

The enhanced model successfully answers questions about:
- Guild structure and leadership
- Character information and stats
- Available quests and their details
- Resource management
- Rank progression
- Allies and enemies
- Membership requirements

## 🎮 Example Queries

Try these sample questions with the enhanced model:

- "What is the Shadowmoon Guild?"
- "Who leads the Magic Division?"
- "What quests are available?"
- "Tell me about Thorin Ironbeard"
- "What are the different ranks in the guild?"
- "How do I join the guild?"

## 🔄 Customization

### Adding New Data
1. Update `rpg_organization_data.json` with new characters, quests, or information
2. Generate new training examples in `rpg_training_data.jsonl`
3. Update the system prompt in `rpg_enhanced_system_prompt.txt`
4. Re-run the fine-tuning process

### Modifying the Guild
- Change character names, stats, or backgrounds
- Add new quests or modify existing ones
- Update organizational structure
- Modify resources and facilities

## 📚 Files Description

- **`rpg_organization_data.json`**: Complete dataset of the RPG guild
- **`rpg_training_data.jsonl`**: Training examples for fine-tuning
- **`fine_tune_rpg.py`**: Main fine-tuning script
- **`test_rpg_model.py`**: Test script for enhanced responses
- **`rpg_enhanced_system_prompt.txt`**: Enhanced system prompt with RPG data
- **`FINE_TUNING_INSTRUCTIONS.md`**: Detailed implementation guide

## 🚨 Troubleshooting

### Common Issues
1. **LLM not responding**: Ensure your local LLM is running on port 1234
2. **JSON parsing errors**: Check the format of `rpg_training_data.jsonl`
3. **Import errors**: Install required Python packages

### Getting Help
- Check the generated log files for error messages
- Verify your LLM endpoint is accessible
- Ensure all JSON files are properly formatted

## 🎯 Next Steps

1. **Expand the Dataset**: Add more characters, quests, and organizational details
2. **Implement RAG**: Create a vector database for more sophisticated retrieval
3. **Add More Guilds**: Create datasets for multiple organizations
4. **Interactive Interface**: Build a web interface for querying the enhanced model
5. **Real-time Updates**: Implement dynamic data updates

## 📄 License

This project is open source and available under the MIT License.

---

**Happy adventuring with your fine-tuned RPG AI assistant!** 🎲⚔️
# AITrainingModel
