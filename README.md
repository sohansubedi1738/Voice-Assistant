# Michael – Personal Voice Assistant 🎙️

Michael is a Python-based personal voice assistant developed as a hands-on project to explore voice recognition, automation, API integration, and local AI.

It can recognize voice commands, open websites, play music, provide weather updates, and hold AI-powered conversations using a locally running language model.

## ✨ Features

- **Wake Word Detection:** Activate Michael by saying "Michael".
- **Website Launcher:** Open Google, YouTube, Facebook, and Instagram using voice commands.
- **Music Player:** Play songs from a predefined music library.
- **Weather Updates:** Retrieve weather information for a specified city using Open-Meteo.
- **AI Conversation:** Chat with a locally running Qwen 2.5 3B model through Ollama.
- **Conversation History:** Maintains context during AI mode and resets it when AI mode ends.
- **Voice Responses:** Uses Windows Speech API (SAPI) for text-to-speech.
- **Custom AI Personality:** Uses a system prompt to encourage short and conversational responses.

## 🛠️ Technologies Used

| Technology | Purpose |
| Python = Core programming language |
| SpeechRecognition = Speech recognition |
| PyAudio = Microphone input |
| PyWin32 = Windows SAPI , Text-to-speech |
| Ollama = Local AI model runtime |
| Qwen 2.5 3B = AI conversation model |
| Open-Meteo API = Weather information |
| Requests = HTTP requests |
| Git & GitHub = Version control |

## 📁 Project Structure

```text
Jarvis/
│
├── .venv/              # Python virtual environment
├── main.py             # Main program and voice command handling
├── ai.py               # AI conversation and history management
├── weather.py          # Weather information retrieval
├── musiclibrary.py     # Music library
├── .gitignore          # Files excluded from Git
└── README.md            # Project documentation
```

## ⚙️ Requirements

- Windows operating system
- Python 3
- Microphone
- Internet connection for speech recognition, weather updates, and website access
- Ollama installed
- Qwen 2.5 3B model downloaded

## 🚀 Installation and Setup

**1. Open PowerShell and navigate to the project directory**

```powershell
cd "C:\Users\HP\OneDrive\Documents\AI AGENT JOURNEY\Jarvis"
```

**2. Activate the virtual environment**

```powershell
.venv\Scripts\activate
```

**3. Install the required Python packages**

```powershell
pip install SpeechRecognition PyAudio pywin32 requests ollama
```

**4. Install Ollama**

Download Ollama from:

https://ollama.com/

**5. Download the AI model**

```powershell
ollama pull qwen2.5:3b
```

**6. Run Michael**

```powershell
python main.py
```

## 🎤 How to Use Michael

After launching the program, say:

**Wake Word**

- "Michael"

**Website Commands**

- "Open Google"
- "Open YouTube"
- "Open Facebook"
- "Open Instagram"

**Music Commands**

- "Play Perfect"
- "Play Faded"
- "Play Believer"

**Weather Commands**

- "Weather in Pokhara"
- "Weather in Kathmandu"

**AI Conversation**

1. Say "Michael".
2. Say "AI mode" to activate AI conversation.
3. Ask questions and continue the conversation.
4. Say "Stop Michael" to exit AI mode.

## 🤖 AI Model

Michael uses Qwen 2.5 3B through Ollama to provide local AI conversations.

A system prompt defines Michael's personality and encourages concise, conversational answers.

Conversation history is maintained during AI mode and reset when the user exits.

## 🔮 Future Improvements

- Improved speech recognition.
- Additional voice commands.
- Better error handling.
- More AI capabilities.
- Improved conversation experience.

## 👨‍💻 Author

**Sohan Subedi**

GitHub: https://github.com/sohansubedi1738