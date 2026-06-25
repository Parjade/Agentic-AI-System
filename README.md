# 🤖 Agentic AI System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge\&logo=python)

![LangGraph](https://img.shields.io/badge/LangGraph-Agent-orange?style=for-the-badge)

![LangChain](https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge)

![Groq](https://img.shields.io/badge/Groq-LLaMA-red?style=for-the-badge)

![Tavily](https://img.shields.io/badge/Tavily-Search-purple?style=for-the-badge)

![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-ff4b4b?style=for-the-badge\&logo=streamlit)

</p>

---

# 📌 Overview

The **Agentic AI System** is an intelligent AI application capable of dynamically deciding whether to:

* 🔍 Retrieve technical information
* 💻 Generate executable Python code
* ⚡ Execute the generated code
* 📄 Provide explanation, code, execution output, and source references

Unlike traditional chatbots, this system uses an **LLM-powered planner** to intelligently choose the appropriate workflow based on the user's query.

---

# 🌟 Key Features

* 🧠 LLM-Based Intelligent Planner
* 🔍 Technical Information Retrieval using Tavily API
* 💻 Python Code Generation using Groq LLaMA
* ▶️ Automatic Code Execution using Python subprocess
* 📄 Dynamic Response Generation
* 🌐 Interactive Streamlit Interface
* 📚 Technical Source References
* 🔄 Multi-Node Workflow using LangGraph

---

# 🏗️ System Architecture

<p align="center">
<img src="assets/architecture.png" width="950">
</p>

---

# 🖥️ Application Interface

## 🏠 Home Page

<p align="center">
<img src="assets/home.png" width="900">
</p>

---

## 🔍 Technical Search Example

<p align="center">
<img src="assets/search.png" width="900">
</p>

---

## 💻 Code Generation Example

<p align="center">
<img src="assets/code.png" width="900">
</p>

---

## 🤖 Explanation + Code + Execution

<p align="center">
<img src="assets/mixed_query.png" width="900">
</p>

---

# ⚙️ System Workflow

```
User Query
      │
      ▼
Streamlit Interface
      │
      ▼
Planner Node (Groq LLaMA)
      │
 ┌────┴────┐
 ▼         ▼
Search    Code
 Node     Writer
(Tavily) (Groq)
     │        │
     │        ▼
     │   Code Executor
     │ (Python subprocess)
      \      /
       ▼    ▼
 Response Generator
        │
        ▼
 Final Response
```

---

# 🛠️ Technologies Used

* Python
* Streamlit
* LangGraph
* LangChain
* Groq API
* LLaMA 3.3 70B Versatile
* Tavily Search API
* subprocess
* python-dotenv
* NumPy
* scikit-learn

---

# 📂 Project Structure

```
Agentic-AI-System
│
├── app.py
├── agent_graph.py
├── tools.py
├── memory.py
├── streamlit_app.py
├── test.py
│
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
└── assets
    ├── architecture.png
    ├── home.png
    ├── search.png
    ├── code.png
    └── mixed_query.png
```

---

# 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/Parjade/Agentic-AI-System.git
```

### Navigate to Project

```bash
cd Agentic-AI-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Environment File

Create a file named **.env**

```
GROQ_API_KEY=YOUR_GROQ_API_KEY

TAVILY_API_KEY=YOUR_TAVILY_API_KEY
```

### Run Application

```bash
python -m streamlit run streamlit_app.py
```

Open:

```
http://localhost:8501
```

---

# 💬 Example Queries

### Technical Concept

```
What is Machine Learning?
```

---

### Programming

```
Implement Stack using List in Python
```

---

### Mixed Query

```
Difference between KNN and K-Means with sample code
```

---

### Algorithm

```
Explain Binary Search with Python code
```

---

# 🎯 Challenges Addressed

* Intelligent query planning using LLM
* Dynamic routing between search and code generation
* Safe execution of generated Python code
* Cleaning LLM-generated code before execution
* Removing markdown artifacts from generated code
* Combining explanation, executable code, and execution output
* Improving response quality for technical queries

---

# 🔮 Future Enhancements

* Voice-enabled AI Assistant
* Conversation Memory
* Multi-language Code Generation
* Docker Deployment
* Cloud Deployment
* User Authentication
* Chat History
* Additional Programming Languages

---

# 📜 Requirements

```
groq
langgraph
langchain
langchain-core
langchain-community
langchain-tavily
tavily-python
streamlit
python-dotenv
numpy
scikit-learn
matplotlib
pandas
```

---

# 👩‍💻 Author

## **Prajna S**

**Computer Science & Engineering Student**

### Areas of Interest

* Artificial Intelligence
* Agentic AI
* Machine Learning
* Large Language Models (LLMs)
* Python Development
* Intelligent Automation

### GitHub

https://github.com/Parjade

---

# ⭐ If you found this project useful, consider giving it a Star!
