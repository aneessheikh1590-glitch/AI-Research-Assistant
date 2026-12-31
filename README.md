# AI Research Assistant 🔍

An AI-powered research assistant that searches the web, analyzes information, extracts important insights, and generates structured research reports with source references.

<p align="center">

  **🚀 [OPEN LIVE APPLICATION](https://anees-ai-research-assistant.streamlit.app/)**

  **[GitHub Repository](https://github.com/aneessheikh1590-glitch/AI-Research-Assistant)**

</p>

---

## 📌 Project Overview

The **AI Research Assistant** is a Python-based application designed to simplify and automate the research process using Artificial Intelligence and Large Language Models (LLMs).

Instead of manually searching multiple websites and organizing information, users can enter a research topic and receive an AI-generated research report.

The application uses the Tavily Search API to collect relevant web information and an LLM to summarize, analyze, and organize the collected information into a structured report.

It supports two LLM providers:

- **Ollama:** Run language models locally on your computer.
- **Groq:** Use cloud-based LLM inference.

Users can configure their own API credentials through the application sidebar.

### 🎯 Project Objectives

- Automate web-based research.
- Collect and organize relevant information.
- Generate concise research summaries.
- Identify important findings and key concepts.
- Analyze trends and differences.
- Highlight potential contradictions.
- Generate structured reports with clickable source references.

---

## 🚀 Live Demo

**Try the application here:**

### [AI Research Assistant – Open Live App](https://anees-ai-research-assistant.streamlit.app/)

The application is hosted using Streamlit Community Cloud.

Users can configure their own API credentials and generate research reports.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| Topic Input | Accepts a research topic from the user. |
| Web Search | Collects relevant information using Tavily. |
| Data Cleaning | Cleans and processes search results. |
| Deduplication | Removes duplicate search results. |
| Source Ranking | Organizes relevant research sources. |
| Source Summarization | Summarizes collected source information. |
| Executive Summary | Generates an overall research summary. |
| Key Findings | Extracts important research findings. |
| Key Concepts | Identifies important concepts and facts. |
| Trend Analysis | Highlights relevant trends. |
| Comparison | Identifies differences between information. |
| Contradiction Analysis | Highlights potential conflicting information. |
| Structured Report | Generates an organized research report. |
| Source Citations | Provides clickable source references. |
| Markdown Download | Allows users to download their research report. |

---

## 🛠️ Technology Stack

The project is developed using the following technologies:

| Technology | Purpose |
|---|---|
| Python 3.11+ | Core programming language |
| Streamlit | Interactive web application |
| Tavily API | Web search and information retrieval |
| LangChain | LLM integration and orchestration |
| Ollama | Local language model execution |
| Groq API | Cloud-based LLM inference |
| Requests | HTTP communication |
| python-dotenv | Environment variable management |
| Pytest | Automated testing |

---

## 🧠 How the Application Works

The application follows a sequential research pipeline.

```text
          Research Topic
                |
                v
        Input Validation
                |
                v
          Tavily Search
                |
                v
       Information Collection
                |
                v
       Content Processing
                |
                v
       Deduplication & Ranking
                |
                v
      Source Summarization
                |
                v
      Overall Summarization
                |
                v
       Research Analysis
                |
                v
     Findings & Key Concepts
                |
                v
       Report Generation
                |
                v
      Source References
                |
                v
       Markdown Download
```

### Research Workflow Explanation

**1. Topic Input**

The user enters a research topic.

**2. Web Search**

Tavily searches for relevant information from the web.

**3. Content Processing**

Collected search results are cleaned, filtered, deduplicated, and organized.

**4. Summarization**

The selected LLM processes the collected information and generates summaries.

**5. Research Analysis**

The application extracts important findings, concepts, trends, and potential differences.

**6. Report Generation**

The processed information is organized into a structured research report.

**7. Source References**

The report includes clickable references to the collected research sources.

---

## 📊 Research Report Structure

The generated research report is organized into 10 sections:

1. Research Report Title
2. Research Topic
3. Executive Summary
4. Introduction
5. Research Overview
6. Research Findings
7. Important Key Points
8. Trends, Concepts and Analysis
9. Differences and Contradictions
10. Conclusion and References

Users can explore the report through different sections of the application and download it in Markdown format.

---

## 🔑 API Configuration Guide

This project uses a **Bring Your Own Key (BYOK)** approach.

This means users provide their own API credentials instead of depending on the developer's personal API keys.

Three services are involved in the application.

### 1. Tavily API – Web Search

**Purpose:** Searches the internet and collects relevant research information.

How to get your API key:

1. Visit [Tavily](https://tavily.com/).
2. Create an account.
3. Open your API dashboard.
4. Generate an API key.
5. Copy your key.
6. Enter it in the Tavily API Key field in the application sidebar.

**Required:** Yes, for web research.

### 2. Groq API – Cloud LLM

**Purpose:** Processes collected information using a cloud-based language model.

How to get your API key:

1. Visit [Groq Console](https://console.groq.com/).
2. Create an account.
3. Open the API Keys section.
4. Generate a new API key.
5. Copy your key.
6. Enter it in the Groq API Key field in the application sidebar.
7. Select Groq as your LLM provider.

**Required:** Only when using Groq.

### 3. Ollama – Local LLM

**Purpose:** Runs language models locally on your computer.

How to configure Ollama:

1. Visit [Ollama Official Website](https://ollama.com/).
2. Download and install Ollama.
3. Open your terminal.
4. Download a language model.

Recommended model:

```bash
ollama pull llama3.1:8b
```

For computers with limited RAM:

```bash
ollama pull llama3.2:3b
```

5. Select Ollama in the application sidebar.
6. Configure the model name.
7. Make sure the Ollama service is running.

**Required:** No API key is needed for a local Ollama installation.

### API Provider Comparison

| Service | Main Purpose | API Key |
|---|---|---|
| Tavily | Web research | Required |
| Groq | Cloud LLM | Required when selected |
| Ollama | Local LLM | Not required |

**Important:** Tavily is used separately for web search. Groq and Ollama are alternative LLM providers.

Groq model availability, access tiers, and pricing may change. Check the [official Groq model documentation](https://console.groq.com/docs/models) before selecting a model.

---

## ⚙️ Sidebar Configuration

The application provides a configuration panel in the Streamlit sidebar.

Users can configure:

- Tavily API Key
- Groq API Key
- LLM Provider
- Model Name
- Configuration Status

### Configuration Priority

The intended configuration priority is:

1. User-entered sidebar API key.
2. Environment variable loaded from `.env`.
3. Display a configuration warning if the required key is unavailable.

Sidebar credentials are designed not to be written into local source files.

**Note:** Password masking hides the key visually, but it does not prevent the hosted application backend from processing it. Users should only enter API credentials into an application they trust.

---

## 💻 Installation and Local Setup

Follow these steps to run the project on your computer.

### Prerequisites

Before installation, make sure you have:

- Python 3.11 or later.
- Git.
- A Tavily account.
- A Groq account if you want to use Groq.
- Ollama if you want to use local models.

### Step 1: Clone the Repository

```bash
git clone https://github.com/aneessheikh1590-glitch/AI-Research-Assistant.git
```

### Step 2: Open the Project Folder

```bash
cd AI-Research-Assistant
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

You can use `.env.example` as a template.

Example:

```env
TAVILY_API_KEY=your_tavily_api_key
GROQ_API_KEY=your_groq_api_key

LLM_PROVIDER=ollama
OLLAMA_MODEL=llama3.1:8b
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the example values with your own credentials.

Alternatively, enter your API keys directly in the application's sidebar.

**Security Warning:** Never upload your real `.env` file or API credentials to GitHub.

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will start locally.

Open the URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## 📖 How to Use the Application

1. Open the application.
2. Enter your Tavily API key in the sidebar.
3. Select your preferred LLM provider.
4. If using Groq, enter your Groq API key.
5. Select or configure your model.
6. Enter your research topic.
7. Click the **Research** button.
8. Wait for the research pipeline to finish.
9. Explore the generated summary, findings, key points, analysis, and references.
10. Download the complete report in Markdown format.

### Example Research Topics

You can try topics such as:

- Artificial Intelligence Developments in Pakistan.
- Artificial Intelligence in Healthcare.
- Machine Learning in Financial Services.
- Data Science Career Opportunities.
- Generative AI and Its Future.
- Renewable Energy Technologies.
- Cybersecurity and Artificial Intelligence.

---

## 📁 Project Structure

```text
AI-Research-Assistant/
│
├── app.py
│
├── config/
│   └── settings.py
│
├── src/
│   ├── pipeline.py
│   ├── search_engine.py
│   ├── content_processor.py
│   ├── summarizer.py
│   ├── research_analyzer.py
│   └── report_generator.py
│
├── utils/
│   └── helpers.py
│
├── tests/
│   └── test_pipeline.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Main Components

| File | Responsibility |
|---|---|
| `app.py` | Streamlit user interface |
| `config/settings.py` | Application configuration |
| `src/pipeline.py` | Coordinates the research workflow |
| `src/search_engine.py` | Tavily web search |
| `src/content_processor.py` | Cleans and processes search results |
| `src/summarizer.py` | LLM-based summarization |
| `src/research_analyzer.py` | Extracts research findings and insights |
| `src/report_generator.py` | Generates the final research report |
| `utils/helpers.py` | Validation and utility functions |
| `tests/test_pipeline.py` | Pipeline tests |

---

## 🧪 Testing

The project includes automated tests using Pytest.

Run the tests:

```bash
pytest -q
```

Tests should use mocked API responses where possible, so that basic application functionality can be tested without consuming real API credits.

---

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:**

https://anees-ai-research-assistant.streamlit.app/

Deployment platform:

[Streamlit Community Cloud](https://share.streamlit.io/)

### Deployment Configuration

1. Push the project to GitHub.
2. Connect the repository to Streamlit Community Cloud.
3. Select the `main` branch.
4. Set `app.py` as the main application file.
5. Configure application settings if required.
6. Deploy the application.

For a public BYOK application, users should enter their own credentials through the sidebar.

**Ollama Cloud Deployment Note:** Ollama running on your personal computer is not automatically accessible to the cloud-hosted application. Cloud users need a properly accessible Ollama service or another supported cloud LLM provider.

---

## 🔐 Security and Privacy

Security is an important consideration when working with API credentials.

This project follows these intended security practices:

- API keys should not be hardcoded in Python source files.
- `.env` should be excluded from Git tracking.
- `.env.example` should contain placeholders only.
- Password-masked inputs are used for sidebar credentials.
- API keys should not be printed in logs.
- API credentials should not be included in generated reports.
- Sidebar-entered keys should not be permanently written to application files.

**Important Privacy Information:**

When using the public hosted application, API keys entered in the sidebar are processed by the application's backend to communicate with the selected services.

Password masking is not encryption or complete protection against server-side access.

Users should only provide credentials they are comfortable using with the hosted application.

---

## ⚠️ Limitations

The application has some limitations:

1. Research quality depends on the relevance and quality of available search results.
2. The current research workflow primarily uses collected search-result content and snippets rather than guaranteed full-page extraction.
3. AI-generated summaries and findings may contain inaccuracies.
4. Source citations identify references but do not independently verify every generated claim.
5. Local LLM performance depends on available system hardware and RAM.
6. The application may identify potential contradictions, but these require manual verification.
7. The current prompt-injection filtering mechanism is basic.

Users should verify important research findings against their original sources.

---

## 🔮 Future Improvements

Potential future enhancements include:

- Full webpage content extraction.
- PDF report export.
- Research history and saved reports.
- Improved source credibility scoring.
- Advanced fact verification.
- Additional LLM provider integrations.
- Improved prompt-injection protection.
- Multi-topic research.
- Research comparison across multiple reports.

---

## 👨‍💻 Author

**Muhammad Anees**

AI & Data Science Student | AI & Data Science Developer

### Technical Skills

- Python Programming
- NumPy and Pandas
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Matplotlib and Seaborn
- Scikit-learn
- Machine Learning
- Feature Engineering
- n8n Workflow Automation
- LlamaIndex
- Retrieval-Augmented Generation (RAG)

### Connect With Me

- **GitHub:** [aneessheikh1590-glitch](https://github.com/aneessheikh1590-glitch)
- **Email:** [aneessheikh1590@gmail.com](mailto:aneessheikh1590@gmail.com)

---

## ⭐ Acknowledgement

This project was developed as part of my learning journey in Artificial Intelligence and Data Science.

It demonstrates practical implementation of Python, web research, LLM integration, data processing, and AI-powered report generation.

If you find this project useful, consider giving the repository a ⭐ on GitHub.

**Developed by Muhammad Anees**
