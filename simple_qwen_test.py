#!/usr/bin/env python3
"""
Simple test for Qwen-1b-continued-v2 with basic RPG questions
"""

import requests
import json

def test_simple_rpg_questions():
    """Test with simple, direct RPG questions"""
    
    # Simple system prompt
    simple_prompt = "You are a helpful assistant that knows about the Shadowmoon Guild. Answer questions about this RPG guild."
    
    test_questions = [
        "What is the Shadowmoon Guild?",
        "Who is the guild master?",
        "What quests are available?",
        "How many members are there?"
    ]
    
    print("Testing Qwen-1b-continued-v2 with Simple RPG Questions")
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
                        {"role": "system", "content": simple_prompt},
                        {"role": "user", "content": question}
                    ],
                    "temperature": 0.3,
                    "max_tokens": 200,
                    "stream": False
                }
            )
            
            if response.status_code == 200:
                answer = response.json()["choices"][0]["message"]["content"]
                print(f"Answer: {answer}")
            else:
                print(f"Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Error: {str(e)}")
        
        print("\n" + "=" * 60)

def test_with_context():
    """Test with context provided in the user message"""
    
    print("\n" + "=" * 80)
    print("TESTING WITH CONTEXT IN USER MESSAGE")
    print("=" * 80)
    
    context_question = """The Shadowmoon Guild is an adventurer's guild with:
- Guild Master: Thorin Ironbeard (Level 20 Dwarf Paladin)
- Combat Division: 45 members led by Gareth Stormhammer
- Magic Division: 28 members led by Elara Moonwhisper
- Intelligence Division: 22 members led by Zara Shadowstep
- Support Division: 35 members led by Master Craftsman Borin

Available quests:
1. The Lost Artifact of Eldoria (Epic, Level 15+)
2. Goblin Raid Prevention (Easy, Level 3+, In Progress)
3. The Dragon's Riddle (Legendary, Level 18+)

Based on this information, who leads the Magic Division?"""
    
    try:
        response = requests.post(
            "http://localhost:1234/v1/chat/completions",
            headers={"Content-Type": "application/json"},
            json={
                "model": "qwen-1b-continued-v2",
                "messages": [
                    {"role": "user", "content": context_question}
                ],
                "temperature": 0.3,
                "max_tokens": 100,
                "stream": False
            }
        )
        
        if response.status_code == 200:
            answer = response.json()["choices"][0]["message"]["content"]
            print(f"Answer: {answer}")
        else:
            print(f"Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_simple_rpg_questions()
    test_with_context()
