from agents.gemini_helper import ask_gemini

def coder_agent(user_prompt, plan, research):

    prompt = f"""
You are an elite Python engineer.

Generate production-ready code.

User Request:
{user_prompt}

Plan:
{plan}

Research:
{research}
"""

    return ask_gemini(prompt)