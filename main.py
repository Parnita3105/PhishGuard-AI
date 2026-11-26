import traceback
from pathlib import Path
from datetime import datetime

from agent import investigate_email


def main():

    print("\n" + "=" * 55)
    print("       PHISHGUARD AI")
    print("  Autonomous Phishing Investigation Agent")
    print("=" * 55)

    print("\nPaste the suspicious email below.")
    print("When finished, type END on a new line.\n")

    lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    email_text = "\n".join(lines).strip()

    if not email_text:
        print("No email provided. Exiting.")
        return

    print("\n[PHISHGUARD] Starting investigation...\n")

    try:
        result = investigate_email(email_text)

        # Display tool outputs
        print("\n" + "=" * 55)
        print("INVESTIGATION EXECUTION LOG")
        print("=" * 55)

        for message in result["messages"]:
            message_type = type(message).__name__

            if message_type == "ToolMessage":
                print(f"\nTOOL: {message.name}")
                print(message.content)

        report = result["report"]

        # Save reports and execution logs
        log_directory = Path("logs")
        log_directory.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        report_file = log_directory / f"report_{timestamp}.md"
        transcript_file = log_directory / f"transcript_{timestamp}.txt"

        report_file.write_text(report, encoding="utf-8")

        transcript = []

        transcript.append("PHISHGUARD AI EXECUTION TRANSCRIPT")
        transcript.append("=" * 55)
        transcript.append("\nORIGINAL EMAIL:\n" + email_text)
        transcript.append("\nINVESTIGATION PLAN:\n" + result["plan"])

        for message in result["messages"]:
            transcript.append(
                f"\n{type(message).__name__}:\n{message.content}"
            )

            if getattr(message, "tool_calls", None):
                transcript.append(
                    f"TOOL CALLS: {message.tool_calls}"
                )

        transcript_file.write_text(
            "\n".join(transcript),
            encoding="utf-8"
        )

        print("\n[PHISHGUARD] Investigation completed!")
        print(f"Report saved: {report_file}")
        print(f"Transcript saved: {transcript_file}")

    except Exception as error:
        print("\n[ERROR] Investigation could not be completed.")
        traceback.print_exc()


if __name__ == "__main__":
    main()
