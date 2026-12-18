TICKETS = [
    "Hi, I was charged twice for my subscription this month. Please refund the extra charge. Order #48213.",
    "The app crashes every time I open the export page. It started after the latest update. I need this fixed"
    " today, we have a client demo.",
    "How do I change the email address on my account?",
    "It would be great if you added dark mode to the dashboard.",
    "I can't log in and I also think I was charged for a plan I cancelled last month!!",
]

EXPECTED = [
    {"category": "billing", "priority": "high"},
    {"category": "technical", "priority": "high"},
    {"category": "account", "priority": "medium"},
    {"category": "feature_request", "priority": "low"},
    {"category": "billing", "priority": "high"},
]


# TICKETS is a list of five test inputs. Ticket 5 is deliberately ambiguous, with two problems in one message.

