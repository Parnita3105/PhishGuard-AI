
# PhishGuard AI
### Autonomous AI-Powered Phishing Detection and Investigation Agent

## 1. Project Overview

PhishGuard AI is an AI-powered cybersecurity investigation agent developed using Python, LangGraph and Google's Gemini API.

The application accepts suspicious email content in natural language, creates an investigation plan, selects appropriate tools, examines available evidence and generates a structured phishing investigation report.

The project demonstrates agentic AI capabilities such as planning, tool selection, tool execution, error handling and report generation.

## 2. Key Features

- Natural-language suspicious email input.
- Visible investigation plan before execution.
- Email address, URL and domain extraction.
- Suspicious keyword identification.
- Public DNS record investigation.
- Live public web search.
- Gemini-powered tool selection.
- Controlled tool failure simulation.
- Alternative investigation after tool failure.
- Structured Markdown investigation reports.
- Automatic execution transcript generation.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM and tool integration |
| Google Gemini API | AI reasoning and tool selection |
| dnspython | DNS investigation |
| DDGS | Public web search |
| python-dotenv | Environment variable management |
| Pydantic | Data validation support |

## 4. Project Structure

```text
PhishGuard-AI/
│
├── main.py
├── agent.py
├── tools.py
├── config.py
├── test_gemini.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── architecture.mmd
├── project_report.md
│
├── logs/
│   ├── report_*.md
│   └── transcript_*.txt
│
└── venv313/
```

## 5. Installation and Setup

### Prerequisites

- Python 3.13
- Google Gemini API key
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PhishGuard-AI
```

### Step 2: Create a virtual environment

On Windows CMD:

```cmd
py -3.13 -m venv venv313
venv313\Scripts\activate.bat
```

### Step 3: Install dependencies

```cmd
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure the Gemini API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

Never publish your API key or commit the `.env` file to GitHub.

## 6. Running the Application

Make sure the virtual environment is activated.

Run:

```cmd
python main.py
```

Paste the suspicious email into the terminal.

When finished, type:

```text
END
```

PhishGuard AI will start its investigation and generate a report.

## 7. Failure Recovery Demonstration

The project includes a controlled mechanism to simulate a web-search failure.

Enable the test:

```cmd
set PHISHGUARD_TEST_FAILURE=true
```

Run the application:

```cmd
python main.py
```

During the test, the web-search tool returns a simulated error. The agent receives the error and attempts an alternative investigation step using DNS lookup.

Disable the test:

```cmd
set PHISHGUARD_TEST_FAILURE=false
```

## 8. Investigation Tools

### 8.1 Email Analysis Tool

Extracts:
- Email addresses
- URLs
- Domains
- Suspicious wording and indicators

### 8.2 DNS Lookup Tool

Checks publicly available:
- A records
- MX records
- NS records
- TXT records

### 8.3 Web Search Tool

Searches public web information related to suspicious domains and possible phishing reports.

## 9. Output and Logging

The application automatically creates a `logs` directory containing:

- Markdown investigation reports.
- Execution transcripts.
- Tool outputs and investigation details.

These files can be used to review and demonstrate individual investigation runs.

## 10. Safety Considerations

- Email content is treated as untrusted input.
- Suspicious URLs are not opened by the application.
- Credentials are never submitted.
- DNS failures are not treated as proof of malicious activity.
- Synthetic `.example` domains are treated as test scenarios.
- Findings should be reviewed by a human security analyst.

## 11. Limitations

- Investigation depends on public DNS and web-search availability.
- The application does not execute suspicious files.
- It does not perform malware sandboxing.
- It does not independently verify every reported phishing incident.
- AI-generated findings may require human validation.

## 12. Future Enhancements

- Integration with threat intelligence APIs.
- URL reputation checking.
- Email authentication analysis (SPF, DKIM and DMARC).
- Malware attachment analysis in an isolated sandbox.
- A web-based investigation dashboard.
- More advanced security event correlation.

## 13. Conclusion

PhishGuard AI demonstrates how agentic AI can assist cybersecurity investigations through planning, tool usage, error handling and structured reporting.

The project combines language-model capabilities with practical Python-based investigation tools to create an extensible phishing investigation workflow.
