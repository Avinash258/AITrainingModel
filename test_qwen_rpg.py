#!/usr/bin/env python3
"""
Test script for the Qwen-1b-continued-v2 RPG-enhanced model
"""

import requests
import json

def test_qwen_rpg_queries():
    """Test various RPG-related queries with Qwen model"""
    
    # Enhanced system prompt with RPG data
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

    test_questions = [
        "What is the Shadowmoon Guild?",
        "Who leads the Magic Division?",
        "What quests are available?",
        "Tell me about Thorin Ironbeard",
        "What level is Thorin Ironbeard?",
        "What's the easiest quest?",
        "Who is Marcus Ironfist?",
        "What's the guild's motto?",
        "Where is the guild located?",
        "How many members does the guild have total?",
        "What's the most dangerous quest available?",
        "What resources does the guild have?",
        "Who are the guild's allies and enemies?",
        "What are the different ranks in the guild?",
        "How do I join the guild?"
    ]
    
    print("Testing Qwen-1b-continued-v2 RPG-Enhanced Model")
    print("=" * 60)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. Question: {question}")
        print("-" * 40)
        
        try:
            response = requests.post(
                "http://localhost:1234/v1/chat/completions",
                headers={"Content-Type": "application/json"},
                json={
                    "model": "qwen-1b-continued-v2",
                    "messages": [
                        {"role": "system", "content": rpg_system_prompt},
                        {"role": "user", "content": question}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 500,
                    "stream": False
                }
            )
            
            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
                print(f"Answer: {answer.encode('utf-8', errors='ignore').decode('utf-8')}")
            else:
                print(f"Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Error: {str(e)}")
        
        print("\n" + "=" * 60)

def test_before_after():
    """Test model responses before and after enhancement"""
    print("\n" + "=" * 80)
    print("BEFORE vs AFTER COMPARISON")
    print("=" * 80)
    
    # Test without enhanced prompt
    print("\n1. WITHOUT Enhanced Prompt:")
    print("-" * 40)
    
    try:
        response = requests.post(
            "http://localhost:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "qwen-1b-continued-v2",
                "messages": [
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": "What is the Shadowmoon Guild?"}
                ],
                "temperature": 0.7,
                "max_tokens": 300,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            print(f"Answer: {answer.encode('utf-8', errors='ignore').decode('utf-8')}")
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {str(e)}")
    
    # Test with enhanced prompt
    print("\n2. WITH Enhanced Prompt:")
    print("-" * 40)
    
    enhanced_prompt = """You are an AI assistant specialized in RPG organizational data for the Shadowmoon Guild. 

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
    
    try:
        response = requests.post(
            "http://localhost:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "qwen-1b-continued-v2",
                "messages": [
                    {"role": "system", "content": enhanced_prompt},
                    {"role": "user", "content": "What is the Shadowmoon Guild?"}
                ],
                "temperature": 0.7,
                "max_tokens": 300,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            print(f"Answer: {answer.encode('utf-8', errors='ignore').decode('utf-8')}")
        else:
            print(f"Error: {response.status_code}")
            
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_qwen_rpg_queries()
    test_before_after()
