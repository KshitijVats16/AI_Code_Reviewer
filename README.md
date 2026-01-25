# 🛡️ AI Code Review & Documentation Assistant

AI-powered tool that analyzes Python and Java code for bugs, security risks, and generates documentation using OpenAI GPT-4 with prompt chaining.

## ✨ Features

- 🐛 **Code Smell Detection** - Identifies anti-patterns and bad practices
- 🔒 **Security Analysis** - Detects SQL injection, XSS, and security vulnerabilities
- 🏗️ **Code Refactoring** - Suggests improved code structure
- 📚 **Auto Documentation** - Generates README and inline comments
- 🔗 **GitHub Integration** - Fetch and analyze code from GitHub URLs
- 📊 **Call Graph Visualization** - Visual representation using Graphviz

## 🚀 Tech Stack

- **Frontend:** Streamlit
- **AI Engine:** OpenAI GPT-4 Mini
- **Technique:** Prompt Chaining (3-step analysis)
- **Languages:** Python, Java
- **Visualization:** Graphviz

## 📦 Installation
```bash
# Clone the repository
git clone https://github.com/KshitijVats16/AI_Code_Reviewer.git
cd AI_Code_Reviewer

# Install dependencies
pip install -r requirements.txt
```

## ⚙️ Setup

1. Create a `.env` file in the project root
2. Add your OpenAI API key:
```
   OPENAI_API_KEY=your-api-key-here
```

## 🎮 Usage
```bash
streamlit run main.py
```

### How to Use:
1. **Upload** a `.py` or `.java` file, OR
2. **Paste** your code directly, OR
3. **Enter** a GitHub file URL

Click **"Run Chained Analysis"** to receive:
- Detailed code audit
- Refactored code suggestions
- Complexity metrics
- Auto-generated documentation
- Call graph visualization

## 🔄 How It Works - 3-Step Prompt Chain
```
User Code Input
      ↓
[1] Auditor Agent → Identifies bugs & security risks
      ↓
[2] Architect Agent → Refactors code & analyzes complexity
      ↓
[3] Documenter Agent → Generates README & call graphs
      ↓
Final Report Output
```

## 🎯 Project Objectives

- Automate code review process
- Reduce technical debt
- Improve code maintainability
- Generate instant documentation
- Enhance code security

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📄 License

MIT License

## 👨‍💻 Author

**Kshitij Vats**
- GitHub: [@KshitijVats16](https://github.com/KshitijVats16)
