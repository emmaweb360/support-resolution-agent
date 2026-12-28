"""Support ticket triage and resolution routing."""


def triage(message):
    text = message.lower()
    if any(w in text for w in ("urgent", "down", "cannot login", "outage")):
        priority, queue = "high", "escalations"
    elif any(w in text for w in ("refund", "billing", "invoice")):
        priority, queue = "medium", "billing"
    else:
        priority, queue = "low", "general"
    return {"priority": priority, "queue": queue, "reply": "Thanks for contacting support. We are looking into your request."}


def main():
    print(triage("Urgent: our service is down"))


if __name__ == "__main__":
    main()
