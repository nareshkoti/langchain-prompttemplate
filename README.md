# 🚀 LangChain Prompt Template with Groq (Streaming CLI)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-Fast%20Inference-F55036)
![uv](https://img.shields.io/badge/Package%20Manager-uv-DE5FE9)
![Code Style: Black](https://img.shields.io/badge/Code%20Style-Black-000000)

A simple Python command-line application built with **LangChain** and **Groq** that explains any topic in simple terms from the perspective of a chosen role—streaming the response token-by-token in real time.

---

## ✨ Features

- **Role-Based Prompting:** Uses `ChatPromptTemplate` with `system` and `user` roles to dynamically shape the AI's persona and explanation style.
- **Fast Inference with Groq:** Connects to Groq's LLM API via `langchain-groq`.
- **Real-Time Streaming:** Streams output chunk-by-chunk to the terminal using `chain.stream()` and `StrOutputParser()`.
- **Modern Dependency Management:** Uses [`uv`](https://docs.astral.sh/uv/) for fast virtual environment creation and package installation, plus `black` for code formatting.

---

## 📋 Prerequisites

Before running the project, make sure you have:

1. **Python 3.10+** installed.
2. **`uv`** installed ([installation guide](https://docs.astral.sh/uv/getting-started/installation/)).
3. A **Groq API Key** from the [Groq Console](https://console.groq.com/).

---

## 📁 Project Structure

```text
prompt-template-langchain/
├── .env               # Environment variables (DO NOT commit)
├── .gitignore
├── main.py            # Entry point for the streaming CLI
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
└── README.md          # Project documentation
```

---

## 🛠️ Step-by-Step Setup

### 1. Clone or Navigate to the Project Folder

Open your terminal (PowerShell, Command Prompt, or Bash) and move into the project directory:

```powershell
cd path\to\prompt-template-langchain
```

### 2. Install Dependencies Using `uv`

Install all required packages (`langchain-core`, `langchain-groq`, `python-dotenv`) and the development formatter (`black`):

```powershell
uv add langchain-core langchain-groq python-dotenv
uv add --dev black
```

> **Note:** If `pyproject.toml` and `uv.lock` already exist in your folder, you can simply run `uv sync` to install everything automatically.

### 3. Configure Environment Variables

Create a `.env` file in the root directory of the project and add your Groq API key and desired model name:

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=openai/gpt-oss-20b
```

> **Note:** You can replace `openai/gpt-oss-20b` with any supported Groq model (such as `llama-3.3-70b-versatile`). Never commit your `.env` file to version control.

---

## ▶️ How to Run the Application

Run the script using `uv`:

```powershell
uv run main.py
```

### Example Usage

```text
Enter a topic to explain: Kubernetes
Enter a role to assume: High school science teacher

Think of Kubernetes like a smart school principal managing classrooms...
```

---

## 🧠 How the Code Works

1. **Load Environment Variables:** `load_dotenv()` reads `GROQ_API_KEY` and `MODEL_NAME` from your `.env` file.
2. **Build the Prompt Template:** `ChatPromptTemplate.from_messages()` defines a system message (`You are a {role}.`) and a user message (`Explain me {topic} in simple terms.`).
3. **Initialize the LLM:** `ChatGroq` connects to Groq using your configured model and API key.
4. **Create the LCEL Chain:** `prompt_template | llm | StrOutputParser()` pipes the formatted prompt into the model and parses the response into plain text strings.
5. **Stream the Output:** `chain.stream(inputs)` yields each text chunk as soon as it is generated, printing it immediately with `end=""` and `flush=True`.

---

## 🎨 Code Formatting

To format the codebase using Black, run:

```powershell
uv run black .
```