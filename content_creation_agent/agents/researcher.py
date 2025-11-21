from crewai import Agent
from crewai_tools import SerperDevTool

researcher_agent = Agent(
    role='Research Specialist',
    goal='Conduct thorough research on given topics',
    backstory='Expert researcher with deep knowledge in various domains',
    tools=[SerperDevTool()],
    verbose=True,
    allow_delegation=False
)