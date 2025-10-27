# 🎲 ChartBot - RPG Guild Assistant

A ChatGPT-like web interface for your RPG-trained LLM, specialized in the Shadowmoon Guild data.

## ✨ Features

- **ChatGPT-like Interface**: Clean, modern web UI similar to ChatGPT
- **RPG Specialized**: Trained specifically on Shadowmoon Guild data
- **Real-time Chat**: Interactive conversation with your trained LLM
- **Session Management**: Maintains conversation history
- **Responsive Design**: Works on desktop and mobile
- **Status Monitoring**: Shows LLM server connection status
- **Example Questions**: Quick-start questions to get you going

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Your LLM server running on `http://localhost:1234`
- The `gemma-3-1b-it-qat` model available

### Installation & Setup

1. **Install Requirements**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start Your LLM Server**:
   Make sure your LLM server is running on port 1234 with the gemma model.

3. **Start ChartBot**:
   ```bash
   python start_chartbot.py
   ```
   
   Or on Windows:
   ```cmd
   start_chartbot.bat
   ```

4. **Open in Browser**:
   Navigate to `http://localhost:5000`

## 🎮 Usage

### Example Questions to Try:
- "What is the Shadowmoon Guild?"
- "Who leads the Magic Division?"
- "What quests are available?"
- "Tell me about Thorin Ironbeard"
- "What resources does the guild have?"
- "How do I join the guild?"
- "What are the different ranks?"
- "Who are the guild's allies and enemies?"

### Features:
- **Type your questions** in the input box
- **Click example questions** to get started quickly
- **Clear chat** to start a new conversation
- **View status** in the top-right corner
- **Responsive design** works on all devices

## 🏗️ Architecture

### Backend (Flask)
- `chartbot_app.py`: Main Flask application
- Handles chat API endpoints
- Manages conversation history
- Integrates with your LLM server

### Frontend (HTML/CSS/JavaScript)
- `templates/index.html`: ChatGPT-like interface
- Real-time chat functionality
- Responsive design
- Status monitoring

### LLM Integration
- Uses your trained `gemma-3-1b-it-qat` model
- Enhanced system prompt with RPG data
- Maintains conversation context
- Error handling and fallbacks

## 📁 File Structure

```
AviChartBot/
├── chartbot_app.py              # Main Flask application
├── start_chartbot.py            # Startup script
├── start_chartbot.bat           # Windows batch file
├── requirements.txt             # Python dependencies
├── templates/
│   └── index.html              # Web interface
├── rpg_organization_data.json   # RPG dataset
├── rpg_enhanced_system_prompt.txt # System prompt
└── CHARTBOT_README.md          # This file
```

## 🔧 Configuration

### LLM Server Settings
Edit `chartbot_app.py` to modify:
- `LLM_BASE_URL`: Your LLM server URL (default: http://localhost:1234)
- `MODEL_NAME`: Model name (default: gemma-3-1b-it-qat)
- `RPG_SYSTEM_PROMPT`: System prompt for RPG context

### Web Server Settings
- **Port**: 5000 (default)
- **Host**: 0.0.0.0 (accessible from network)
- **Debug**: True (for development)

## 🛠️ Troubleshooting

### Common Issues:

1. **"LLM server not responding"**
   - Check if your LLM server is running on port 1234
   - Verify the model is loaded and available

2. **"Cannot connect to LLM server"**
   - Ensure the server is accessible
   - Check firewall settings
   - Verify the URL in `chartbot_app.py`

3. **"Module not found" errors**
   - Run `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Web interface not loading**
   - Check if port 5000 is available
   - Try accessing `http://127.0.0.1:5000`
   - Check console for error messages

### Debug Mode:
The app runs in debug mode by default. Check the console for detailed error messages.

## 🎯 Customization

### Adding New RPG Data:
1. Update `rpg_organization_data.json`
2. Modify `RPG_SYSTEM_PROMPT` in `chartbot_app.py`
3. Restart the application

### Changing the Interface:
1. Edit `templates/index.html`
2. Modify CSS styles
3. Add new JavaScript functionality

### Adding New Features:
1. Add new routes in `chartbot_app.py`
2. Update the frontend in `templates/index.html`
3. Test thoroughly

## 📊 Performance

### Optimization Tips:
- **Conversation History**: Limited to last 10 messages to avoid token limits
- **Response Time**: Depends on your LLM server performance
- **Memory Usage**: Minimal Flask app overhead
- **Concurrent Users**: Limited by your LLM server capacity

## 🔒 Security Notes

- **Development Mode**: App runs in debug mode (not for production)
- **Secret Key**: Change the secret key in production
- **CORS**: Configure for production deployment
- **Rate Limiting**: Consider adding rate limiting for production

## 🚀 Production Deployment

For production deployment:
1. Set `debug=False` in `chartbot_app.py`
2. Use a production WSGI server (gunicorn, uWSGI)
3. Configure reverse proxy (nginx)
4. Set up SSL certificates
5. Implement proper logging and monitoring

## 📝 License

This project is open source and available under the MIT License.

---

**Happy chatting with your RPG Guild Assistant!** 🎲⚔️
