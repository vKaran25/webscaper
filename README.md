# 🕸️ AI-Powered Web Scraper (Python + Google Gemma + LangChain)

## 📌 Overview
This project combines **web scraping** with **AI-driven DOM querying**.  
Instead of just dumping HTML, it:
1. Scrapes static and dynamic sites.
2. Displays the **DOM content** in a **Streamlit UI**.
3. Lets you **talk to the DOM** via natural language commands using **Google Gemma** (through LangChain).

## 🚀 Features
- Extracts HTML using **BeautifulSoup** and **Selenium**.
- Displays scraped DOM directly in the dashboard.
- Accepts **natural language commands** to extract specific elements (e.g., headlines, prices, links).
- AI-powered DOM parsing via **Google Gemma + LangChain**.

## 🛠️ Tech Stack
- **Python 3.10+**
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Selenium](https://selenium.dev/)
- [Streamlit](https://streamlit.io/)
- [LangChain](https://python.langchain.com/)
- [Google Gemma](https://ai.google.dev/gemma)

## 📦 Installation

```bash
git clone https://github.com/yourusername/ai-webscraper.git
cd ai-webscraper
pip install -r requirements.txt
