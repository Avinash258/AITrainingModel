#!/usr/bin/env python3
"""
Simple training approach for Qwen-1b-continued-v2
This model seems to work better with direct user prompts rather than system prompts
"""

import requests
import json

def test_qwen_basic():
    """Test basic functionality of Qwen model"""
    print("Testing Qwen-1b-continued-v2 Basic Functionality")
    print("=" * 50)
    
    # Test 1: Simple math
    print("\n1. Simple Math Test:")
    try:
        response = requests.post(
            "http://localhost:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "qwen-1b-continued-v2",
                "messages": [{"role": "user", "content": "What is 5 + 3?"}],
                "temperature": 0.1,
                "max_tokens": 20,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            print(f"Answer: {answer}")
        else:
            print(f"Error: {response.status_code}")
    except Exception as e:
        print(f"Error: {str(e)}")
    
    # Test 2: Simple question
    print("\n2. Simple Question Test:")
    try:
        response = requests.post(
            "http://localhost:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "qwen-1b-continued-v2",
                "messages": [{"role": "user", "content": "What color is the sky?"}],
                "temperature": 0.1,
                "max_tokens": 20,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            print(f"Answer: {answer}")
        else:
            print(f"Error: {response.status_code}")
    except Exception as e:
        print(f"Error: {str(e)}")

def test_rpg_with_context():
    """Test RPG questions with context in the user message"""
    print("\n" + "=" * 60)
    print("Testing RPG Questions with Context")
    print("=" * 60)
    
    # Test with context provided directly in user message
    rpg_questions = [
        {
            "question": "In a fantasy RPG, there is a guild called Shadowmoon Guild. The guild master is Thorin Ironbeard, a Level 20 Dwarf Paladin. Who is the guild master?",
            "expected": "Thorin Ironbeard"
        },
        {
            "question": "The Shadowmoon Guild has 4 divisions: Combat (45 members), Magic (28 members), Intelligence (22 members), and Support (35 members). How many total members are there?",
            "expected": "130"
        },
        {
            "question": "The Shadowmoon Guild's motto is 'Through darkness, we find light'. What is their motto?",
            "expected": "Through darkness, we find light"
        }
    ]
    
    for i, test in enumerate(rpg_questions, 1):
        print(f"\n{i}. Question: {test['question']}")
        print(f"Expected: {test['expected']}")
        print("-" * 40)
        
        try:
            response = requests.post(
                "http://localhost:1234/v1/chat/completions",
                headers={"Content-Type": "application/json"},
                json={
                    "model": "qwen-1b-continued-v2",
                    "messages": [{"role": "user", "content": test['question']}],
                    "temperature": 0.1,
                    "max_tokens": 50,
                    "stream": False
                }
            )
            
            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
                print(f"Answer: {answer}")
            else:
                print(f"Error: {response.status_code}")
        except Exception as e:
            print(f"Error: {str(e)}")
        
        print("\n" + "=" * 60)

def create_simple_training_data():
    """Create simple training data that works with Qwen's limitations"""
    print("\n" + "=" * 60)
    print("Creating Simple Training Data")
    print("=" * 60)
    
    # Create a simple knowledge base approach
    rpg_knowledge = {
        "guild_name": "Shadowmoon Guild",
        "guild_master": "Thorin Ironbeard",
        "guild_master_level": "20",
        "guild_master_class": "Dwarf Paladin",
        "motto": "Through darkness, we find light",
        "divisions": {
            "Combat": {"members": 45, "leader": "Gareth Stormhammer"},
            "Magic": {"members": 28, "leader": "Elara Moonwhisper"},
            "Intelligence": {"members": 22, "leader": "Zara Shadowstep"},
            "Support": {"members": 35, "leader": "Master Craftsman Borin"}
        },
        "total_members": 130,
        "quests": [
            {"name": "The Lost Artifact of Eldoria", "difficulty": "Epic", "level": "15+"},
            {"name": "Goblin Raid Prevention", "difficulty": "Easy", "level": "3+"},
            {"name": "The Dragon's Riddle", "difficulty": "Legendary", "level": "18+"}
        ]
    }
    
    # Save knowledge base
    with open("rpg_knowledge_base.json", "w", encoding="utf-8") as f:
        json.dump(rpg_knowledge, f, indent=2, ensure_ascii=False)
    
    print("Knowledge base created: rpg_knowledge_base.json")
    
    # Create simple training examples
    training_examples = [
        {
            "input": "What is the name of the guild?",
            "output": "The guild is called the Shadowmoon Guild."
        },
        {
            "input": "Who is the guild master?",
            "output": "The guild master is Thorin Ironbeard, a Level 20 Dwarf Paladin."
        },
        {
            "input": "What is the guild's motto?",
            "output": "The guild's motto is 'Through darkness, we find light'."
        },
        {
            "input": "How many members does the guild have?",
            "output": "The Shadowmoon Guild has 130 total members across all divisions."
        },
        {
            "input": "Who leads the Magic Division?",
            "output": "Elara Moonwhisper leads the Magic Division with 28 members."
        }
    ]
    
    # Save training examples
    with open("simple_rpg_training.json", "w", encoding="utf-8") as f:
        json.dump(training_examples, f, indent=2, ensure_ascii=False)
    
    print("Training examples created: simple_rpg_training.json")
    
    return rpg_knowledge, training_examples

def test_with_knowledge_base():
    """Test using the knowledge base approach"""
    print("\n" + "=" * 60)
    print("Testing with Knowledge Base Approach")
    print("=" * 60)
    
    # Load knowledge base
    try:
        with open("rpg_knowledge_base.json", "r", encoding="utf-8") as f:
            knowledge = json.load(f)
        
        # Test questions with knowledge base context
        test_questions = [
            f"The Shadowmoon Guild is led by {knowledge['guild_master']}, a Level {knowledge['guild_master_level']} {knowledge['guild_master_class']}. Who is the guild master?",
            f"The Shadowmoon Guild has {knowledge['total_members']} total members. How many members are there?",
            f"The Shadowmoon Guild's motto is '{knowledge['motto']}'. What is their motto?",
            f"The Magic Division is led by {knowledge['divisions']['Magic']['leader']} with {knowledge['divisions']['Magic']['members']} members. Who leads the Magic Division?"
        ]
        
        for i, question in enumerate(test_questions, 1):
            print(f"\n{i}. Question: {question}")
            print("-" * 40)
            
            try:
                response = requests.post(
                    "http://localhost:1234/v1/chat/completions",
                    headers={"Content-Type": "application/json"},
                    json={
                        "model": "qwen-1b-continued-v2",
                        "messages": [{"role": "user", "content": question}],
                        "temperature": 0.1,
                        "max_tokens": 50,
                        "stream": False
                    }
                )
                
                if response.status_code == 200:
                    answer = response.json()["choices"][0]["message"]["content"]
                    print(f"Answer: {answer}")
                else:
                    print(f"Error: {response.status_code}")
            except Exception as e:
                print(f"Error: {str(e)}")
            
            print("\n" + "=" * 60)
            
    except FileNotFoundError:
        print("Knowledge base not found. Please run create_simple_training_data() first.")

def main():
    print("Qwen-1b-continued-v2 Simple Training Approach")
    print("=" * 50)
    
    # Test basic functionality
    test_qwen_basic()
    
    # Test RPG with context
    test_rpg_with_context()
    
    # Create training data
    knowledge, examples = create_simple_training_data()
    
    # Test with knowledge base
    test_with_knowledge_base()
    
    print("\nTraining approach complete!")
    print("This approach works around Qwen's limitations by:")
    print("1. Providing context directly in user messages")
    print("2. Using simple, direct questions")
    print("3. Creating a knowledge base for reference")
    print("4. Avoiding complex system prompts")

if __name__ == "__main__":
    main()
