from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.coder import coder_agent
from agents.reviewer import reviewer_agent

async def run_team(user_prompt):

    plan = planner_agent(user_prompt)

    research = researcher_agent(plan)

    code = coder_agent(user_prompt, plan, research)

    review = reviewer_agent(code)

    return {
        "plan": plan,
        "research": research,
        "code": code,
        "review": review
    }