#!/usr/bin/env python3
"""
ChartBot - A ChatGPT-like interface for RPG-trained LLM
Web application using Flask and the trained gemma-3-1b-it-qat model
"""

from flask import Flask, render_template, request, jsonify, session
import requests
import json
import uuid
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
LLM_BASE_URL = "http://localhost:1234"
MODEL_NAME = "gemma-3-1b-it-qat"

# Enhanced system prompt for RPG data
RPG_SYSTEM_PROMPT = """You are an AI assistant specialized in RPG organizational data for the Shadowmoon Guild. 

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

class ChartBot:
    def __init__(self):
        self.conversations = {}
    
    def get_conversation(self, session_id):
        """Get or create a conversation for a session"""
        if session_id not in self.conversations:
            self.conversations[session_id] = []
        return self.conversations[session_id]
    
    def add_message(self, session_id, role, content):
        """Add a message to the conversation"""
        conversation = self.get_conversation(session_id)
        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }
        conversation.append(message)
        return message
    
    def get_llm_response(self, user_message, session_id):
        """Get response from the trained LLM"""
        try:
            # Get conversation history
            conversation = self.get_conversation(session_id)
            
            # Prepare messages for LLM
            messages = [{"role": "system", "content": RPG_SYSTEM_PROMPT}]
            
            # Add recent conversation history (last 10 messages to avoid token limits)
            recent_messages = conversation[-10:] if len(conversation) > 10 else conversation
            messages.extend(recent_messages)
            
            # Add current user message
            messages.append({"role": "user", "content": user_message})
            
            # Call LLM API
            response = requests.post(
                f"{LLM_BASE_URL}/v1/chat/completions",
                headers={"Content-Type": "application/json"},
                json={
                    "model": MODEL_NAME,
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 1000,
                    "stream": False
                },
                timeout=30
            )
            
            if response.status_code == 200:
                llm_response = response.json()["choices"][0]["message"]["content"]
                return llm_response
            else:
                return f"Error: Unable to get response from LLM (Status: {response.status_code})"
                
        except requests.exceptions.RequestException as e:
            return f"Error: Unable to connect to LLM server - {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"

# Initialize ChartBot
chartbot = ChartBot()

@app.route('/')
def index():
    """Main chat interface"""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        session_id = session.get('session_id')
        if not session_id:
            session_id = str(uuid.uuid4())
            session['session_id'] = session_id
        
        # Add user message to conversation
        chartbot.add_message(session_id, 'user', user_message)
        
        # Get LLM response
        bot_response = chartbot.get_llm_response(user_message, session_id)
        
        # Add bot response to conversation
        chartbot.add_message(session_id, 'assistant', bot_response)
        
        return jsonify({
            'response': bot_response,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/clear', methods=['POST'])
def clear_chat():
    """Clear conversation history"""
    try:
        session_id = session.get('session_id')
        if session_id and session_id in chartbot.conversations:
            chartbot.conversations[session_id] = []
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def get_history():
    """Get conversation history"""
    try:
        session_id = session.get('session_id')
        if session_id:
            conversation = chartbot.get_conversation(session_id)
            return jsonify({'history': conversation})
        return jsonify({'history': []})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status')
def status():
    """Check LLM server status"""
    try:
        response = requests.get(f"{LLM_BASE_URL}/v1/models", timeout=5)
        if response.status_code == 200:
            return jsonify({'status': 'online', 'models': response.json()})
        else:
            return jsonify({'status': 'error', 'message': 'LLM server not responding'})
    except Exception as e:
        return jsonify({'status': 'offline', 'message': str(e)})

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("ChartBot starting...")
    print(f"LLM Server: {LLM_BASE_URL}")
    print(f"Model: {MODEL_NAME}")
    print("Access the app at: http://localhost:6000")
    
    app.run(debug=True, host='0.0.0.0', port=6000)
