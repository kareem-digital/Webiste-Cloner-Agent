# 🤖 AI Website Cloner Agent

An AI-powered website cloning tool built using Python, Streamlit, Playwright, and Azure OpenAI GPT-4o.

The application takes a website URL as input, analyzes the website content and structure, and generates a visually similar website clone in HTML and CSS.

---

## Features

* Enter any website URL
* Automatic website scraping using Playwright
* Website title and content extraction
* AI-powered website analysis using GPT-4o
* Automatic HTML/CSS generation
* Side-by-side comparison of original website and generated clone
* Download generated website as an HTML file

---

## Tech Stack

* Python
* Streamlit
* Playwright
* Azure OpenAI GPT-4o
* BeautifulSoup4

---

## Project Architecture

User URL Input

↓

Playwright Website Scraper

↓

Content Extraction

↓

Azure OpenAI GPT-4o

↓

HTML/CSS Generation

↓

Website Clone Preview

↓

Export HTML

---

## Installation

### Clone Repository

```bash
git clone https://github.com/kareem-digital/Webiste-Cloner-Agent.git

cd Webiste-Cloner-Agent
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright Browser

```bash
playwright install
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
AZURE_OPENAI_API_KEY=your_api_key

AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com

AZURE_OPENAI_DEPLOYMENT=your_deployment_name

AZURE_OPENAI_API_VERSION=2025-01-01-preview
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Usage

1. Enter a website URL.
2. Click Generate.
3. Wait for the AI analysis.
4. View the generated clone.
5. Download the generated HTML file.

---

## Future Improvements

* Vision-based website understanding using screenshots
* Improved visual similarity
* Multi-page website cloning
* React/Tailwind code generation
* Deployment support

---

## Demo

The application demonstrates how Large Language Models can be combined with browser automation to automate website understanding and front-end generation.

---

## Author

Kareem Digital
