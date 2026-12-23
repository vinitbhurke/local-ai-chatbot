# Local Offline AI Chatbot (Python + Ollama)

A completely offline, free AI chatbot built in Pyhton using the offline 'openai' library and **Ollama** ('llama3.2'). It requires **no API keys** and automatically starts and stops the Ollama engine only while the script is running-saving your RAM and battery when not in use.

---

## Prerequisties

Because this project runs locally without cloud APIs, anyone running this code must first install **Ollama** and download the **'llama3.2'** model (~2 GB).

---

## Stpe 1: Install Ollama and Download 'llama3.2' (By OS)

### Linux (Ubuntu / Debian)
1. **Install Ollama:**
    '''bash
    curl -fsSL https://ollama.com | sh
    '''
2. **Download the 'llama3.2' model:**
    '''bash
    ollama pull llama3.2
    '''
3. **Stop Ollama from running in the background:**
    '''bash
    sudo systemctl disable --now ollama
    '''

---

### Windows
1. **Install Ollama:**
    - Download and run the installer from [https://ollama.com](https://ollama.com).
2. **Download the 'llama3.2' model:**
    - Open **Command Prompt** or **Powershell** and run:
    '''powershell
    ollama pull llama3.2
    '''
3. **Stop Ollama from running in the background:**
    - Right-click the **Ollama icon** in the bottom-right system-tray (near the clock) and click **Quit Ollama**.
    - *(Optional)* To prevent it from auto-starting when Windows boots: open **Task Manager** ('Ctrl + Shift + Esc') -> **Startup Apps** -> right-click **Ollama** -> **Disable**.

---

### MacOS
1. **Install Ollama:**
    - Download and unzip the app from [https://ollama.com](https://ollama.com), then move **Ollama.app** into your **Applications** floder and open it once.
    - *(Or install via Homebrew: 'brew install ollama')*
2. **Download the 'llama3.2' model:**
    - Open **Terminal** and run:
    '''bash
    ollama pull llama3.2
    '''
3. **Stop Ollama from running in the background:**
    - Click the **Ollama llama icon** in the top-right macOS menu bar and select **Quit Ollama**.
    - *(Optional)* To stop it from auto-starting at login: go to **System Settings** -> **General** -> **Login Items** and **Ollama**.

---

## Step 2: Step Up & Run the Chatbot

1. **Clone the repository:**
    '''bash
    git clone https://github.com/vinitbhurke/local-ai-chatbot.git
    cd local-ai-chatbot
    '''

2. **Create and activate a virtual environment:**
    - **Linux / macOS:**
    '''bash
    python3 -m venv venv
    source venv/bin/activate
    '''

    - **Windows (Powershell):**
    ''powershell
    python -m venv venv
    venv\Scripts\activate
    '''

3. **Install dependencies:**
    '''bash
    pip install -r requirements.txt
    '''

4. **Run the chatbot:**
    '''bash
    python bot.py
    '''

Type 'exit' or 'quit' to end the conversation- the script will automatically shut down Ollama befoe exiting.