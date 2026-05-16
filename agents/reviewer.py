from agents.gemini_helper import ask_gemini

def reviewer_agent(code):

    prompt = f"""
You are a senior code reviewer.

Review this code and suggest improvements.

Code:
{code}
"""

    return ask_gemini(prompt)