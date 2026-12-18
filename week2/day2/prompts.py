PROMPTS = {
    "v1": "Classify this support ticket and summarize it: {ticket}",
    "v2": """You are a support ticket triage assistant.
    
    Read the ticket and reply with exactly three lines, in this format:
    category: <one of: billing, technical, account, feature_request>
    priority: <one of: low, medium, high>
    summary: <one sentence, max 20 words>

    Rules:
    - Use only the values listed above.
    - If the ticket has several problems, choose the most urgent one for category.
    - Do not add any other text.

    Ticket: {ticket}""",
}

# PROMPTS is a dict from a version name to a template. Naming versions makes it easy to say "v2 beat v1".
# {ticket} is a placeholder in the template text.

# """...""" is a multi-line string, like a Java text block. The only {...} in it is {ticket}, so .format works.
# "You are a ... assistant" is the role. It sets the style and focus.
# The format block shows the exact output shape, one key: value per line.
# <one of: ...> is a closed set of allowed values.
# The rules handle the known problem (several issues in one ticket) and block the extra chatter.

