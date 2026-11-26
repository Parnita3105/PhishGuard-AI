
# PhishGuard AI
## Project Design and Implementation Report

### 1. Objective

PhishGuard AI is an autonomous AI-powered phishing investigation agent developed to investigate suspicious emails. It accepts a natural-language input, plans investigation steps, uses external tools, handles unexpected tool failures and generates a structured security report.

### 2. Architecture and Workflow

The application uses Python, LangGraph and Google's Gemini API. LangGraph manages the workflow through planning, agent execution, tool execution and report-generation stages. Gemini interprets the task and selects appropriate tools based on the available information.

### 3. Tool Integration

Three investigation tools have been implemented:

1. **Email Analysis:** Extracts email addresses, URLs, domains and suspicious wording.
2. **DNS Lookup:** Retrieves public A, MX, NS and TXT records for suspicious domains.
3. **Web Search:** Searches publicly available information related to suspicious domains and possible phishing reports.

### 4. Error Handling and Recovery

A controlled failure mechanism simulates a web-search service failure. During testing, the web-search tool returned a simulated error. The agent recognized the failure and selected DNS lookup as an alternative investigation step. The alternative tool executed successfully, and the agent continued to generate the final report.

### 5. Design Decisions

- **LangGraph:** Used to coordinate the agent workflow.
- **Google Gemini:** Used for natural-language understanding, planning and tool selection.
- **Python:** Used to implement the investigation tools.
- **CLI:** Selected to keep the implementation lightweight.
- **Markdown Logging:** Used to store investigation reports and execution transcripts.

### 6. Limitations

The system relies on public DNS and web-search information. It does not execute suspicious URLs, analyse malware attachments or perform sandbox-based investigations. AI-generated findings require human review.

### 7. Future Improvements

Future enhancements could include threat intelligence API integration, URL reputation analysis, SPF/DKIM/DMARC checks, isolated malware analysis and a web-based investigation dashboard.

### 8. Conclusion

PhishGuard AI demonstrates the practical use of agentic AI in cybersecurity through autonomous planning, tool selection, investigation, failure handling and structured reporting.
