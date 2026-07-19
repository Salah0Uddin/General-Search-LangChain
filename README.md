# 🌟 General Search using LangChain & OpenAI

An AI-powered Streamlit application built with **LangChain** and **OpenAI** that retrieves information about a celebrity, their date of birth, and significant world events around their birth year.

---

## 🚀 Features

- 🔍 Search for any celebrity
- 👤 Get detailed information about the celebrity
- 🎂 Retrieve the celebrity's date of birth
- 🌍 Display five major world events around the birth year
- 💬 Built using LangChain prompt chaining
- 🎨 Interactive web interface with Streamlit
- 🔐 Secure API key management using `.env`

---

## 🛠️ Tech Stack

- Python
- LangChain
- OpenAI API
- Streamlit
- python-dotenv

---

## 📂 Project Structure

```text
General-Search-LangChain/
│
├── .env                 # OpenAI API Key (not uploaded to GitHub)
├── .gitignore
├── main.py
├── example1.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Salah0Uddin/General-Search-LangChain.git
```

Move into the project folder:

```bash
cd General-Search-LangChain
```

Create a virtual environment:

```bash
conda create -p myenv python=3.11
conda activate ./myenv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
OPENAI_API_KEY=your_openai_api_key
```

Run the application:

```bash
streamlit run main.py
```

---

## 📸 Demo

Enter the name of any celebrity to view:

- Celebrity Information
- Date of Birth
- Major World Events

Example:

```
Elon Musk
```

---

## 🔒 Environment Variables

This project uses a `.env` file to securely store the OpenAI API key.

Example:

```text
OPENAI_API_KEY=your_api_key_here
```

---

## 📚 What I Learned

- LangChain Prompt Templates
- LangChain Expression Language (LCEL)
- Prompt Chaining
- OpenAI API Integration
- Streamlit UI Development
- Environment Variable Management using `.env`
- Git & GitHub Workflow

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

## 👨‍💻 Author

**Salah Uddin Mohammed**

- GitHub: https://github.com/Salah0Uddin
- LinkedIn: www.linkedin.com/in/mohammed-salahuddin-68826424b

---
⭐ If you found this project helpful, consider giving it a star!
