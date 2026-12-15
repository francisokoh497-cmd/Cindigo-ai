from flask import Flask, request, jsonify, render_template_string
import datetime
import random

app = Flask(__name__)

# --- YOUR ASSISTANT'S BRAIN ---
# Change this to your name
USER_NAME = "Francis"
ASSISTANT_NAME = "Cindigo AI"

# Simple memory
memory = []

def get_answer(question):
    q = question.lower().strip()
    memory.append(question)

    # Greetings
    if any(w in q for w in ["hello", "hi", "hey", "good morning", "good evening"]):
        return f"Hello {USER_NAME}! How can I help you today? Ask me anything."
    
    # Who are you
    elif "who are you" in q or "your name" in q:
        return f"I'm {ASSISTANT_NAME}, your personal AI assistant built by {USER_NAME}. I can answer questions, tell time, give ideas, and help with your store."
    
    # Time / Date
    elif "time" in q:
        now = datetime.datetime.now()
        return f"It's {now.strftime('%I:%M %p')} right now."
    elif "date" in q or "today" in q:
        now = datetime.datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}."
    
    # Your store
    elif "cindigo" in q or "francis" in q and "store" in q:
        return "Francis Official Store is your store! It sells CINDIGO products. Your support button links to your WhatsApp channel."
    
    # Jokes
    elif "joke" in q:
        jokes = [
            "Why did the phone go to school? To get smarter!",
            "Why did the developer go broke? Because he used up all his cache!",
            "What do you call a fish without eyes? A fsh!"
        ]
        return random.choice(jokes)
    
    # Help
    elif "help" in q or "what can you do" in q:
        return "I can: 1) Answer questions 2) Tell time/date 3) Tell jokes 4) Help with your store 5) Give ideas. Just type your question!"
    
    # Goodbye
    elif "bye" in q:
        return f"Bye {USER_NAME}! Come back anytime."
    
    # Default - Smart fallback
    else:
        return f"Good question! About '{question}' — Here's what I think: That's something worth exploring. Can you tell me more about what you want to know? I can help you break it down, make a plan, or find ideas for it."

# --- WEB PAGE ---
HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Francis AI Assistant</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font-family: sans-serif; background: #0f0f0f; color: white; margin: 0; padding: 0; }
.header { background: #1a1a1a; padding: 15px; text-align: center; font-size: 20px; font-weight: bold; border-bottom: 2px solid #00ff88; }
#chat { height: 70vh; overflow-y: auto; padding: 15px; }
.msg { padding: 10px 14px; border-radius: 12px; margin: 8px 0; max-width: 85%; }
.user { background: #00ff88; color: black; margin-left: auto; text-align: right; }
.ai { background: #222; color: white; }
.input-box { display: flex; padding: 10px; background: #1a1a1a; position: fixed; bottom: 0; width: 100%; box-sizing: border-box; }
input { flex: 1; padding: 12px; border-radius: 20px; border: none; outline: none; font-size: 16px; }
button { background: #00ff88; border: none; padding: 12px 18px; border-radius: 20px; margin-left: 8px; font-weight: bold; }
</style>
</head>
<body>
<div class="header">🤖 Francis AI Assistant</div>
<div id="chat"><div class="msg ai">Hello Francis! I'm your personal AI. Ask me anything!</div></div>
<div class="input-box">
<input id="q" placeholder="Ask me anything..." onkeypress="if(event.keyCode==13) send()">
<button onclick="send()">Send</button>
</div>
<script>
async function send(){
  let q = document.getElementById('q').value;
  if(!q) return;
  let chat = document.getElementById('chat');
  chat.innerHTML += `<div class="msg user">${q}</div>`;
  document.getElementById('q').value = '';
  let res = await fetch('/ask', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({question: q})});
  let data = await res.json();
  chat.innerHTML += `<div class="msg ai">${data.answer}</div>`;
  chat.scrollTop = chat.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    q = data.get('question', '')
    answer = get_answer(q)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    print("Assistant running at http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
