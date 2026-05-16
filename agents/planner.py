from agents.gemini_helper import ask_gemini

def planner_agent(user_prompt):

    prompt = f"""
You are a senior software architect.

Break this request into implementation steps.

Request:
{user_prompt}
"""

    return ask_gemini(prompt)