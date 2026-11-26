
import os
import re
import json
import socket
from urllib.parse import urlparse

import dns.resolver
from ddgs import DDGS
from langchain_core.tools import tool


# Used to demonstrate failure recovery during the assignment.
_failure_triggered = False


@tool
def analyze_email(email_text: str) -> str:
    """Extract sender, URLs, domains and suspicious indicators from email text."""

    urls = re.findall(r'https?://[^\s<>"\']+', email_text)
    email_addresses = re.findall(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', email_text
    )

    domains = []
    for url in urls:
        try:
            domain = urlparse(url).hostname
            if domain:
                domains.append(domain)
        except Exception:
            pass

    indicators = []

    keywords = [
        "urgent", "verify your account", "password",
        "suspended", "click here", "bank details",
        "immediately", "won a prize"
    ]

    lower_text = email_text.lower()

    for keyword in keywords:
        if keyword in lower_text:
            indicators.append(f"Suspicious wording: {keyword}")

    if urls:
        indicators.append("Email contains clickable URLs")

    if not email_addresses:
        indicators.append("No sender email address detected")

    result = {
        "email_addresses": email_addresses,
        "urls": urls,
        "domains": list(set(domains)),
        "suspicious_indicators": indicators
    }

    return json.dumps(result, indent=2)


@tool
def dns_lookup(domain: str) -> str:
    """Check public DNS records for a domain."""

    domain = domain.strip().lower()

    if not re.fullmatch(r"[a-zA-Z0-9.-]+", domain):
        return "Invalid domain format."

    results = {}

    for record_type in ["A", "MX", "NS", "TXT"]:
        try:
            answers = dns.resolver.resolve(
                domain, record_type, lifetime=5
            )
            results[record_type] = [
                str(answer) for answer in answers
            ]
        except Exception as error:
            results[record_type] = f"Unavailable: {str(error)[:150]}"

    return json.dumps(results, indent=2)



@tool
def web_search(query: str) -> str:
    """Search public web results for domain reputation or phishing reports."""

    global _failure_triggered

    # Deliberately simulate one failure for testing.
    if (
        os.getenv("PHISHGUARD_TEST_FAILURE", "false").lower() == "true"
        and not _failure_triggered
    ):
        _failure_triggered = True

        return (
            "TOOL ERROR: Simulated search service failure. "
            "The web search service is temporarily unavailable. "
            "Please recover by using another investigation tool "
            "or retrying the search once."
        )

    try:
        with DDGS() as search:
            results = search.text(query, max_results=5)

        if not results:
            return "No relevant public search results found."

        clean_results = []

        for item in results:
            clean_results.append({
                "title": item.get("title", ""),
                "body": item.get("body", ""),
                "url": item.get("href", "")
            })

        return json.dumps(clean_results, indent=2)

    except Exception as error:
        return f"Web search failed: {str(error)}"



# All tools available to the LangGraph agent.
TOOLS = [
    analyze_email,
    dns_lookup,
    web_search
]
