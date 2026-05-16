from agents.gemini_helper import ask_gemini

def researcher_agent(plan):

    prompt = f"""
You are a technical researcher.

Research best practices for this implementation plan.

Plan:
{plan}
"""

    return ask_gemini(prompt)