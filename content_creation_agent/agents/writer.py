from crewai import Agent

writer_agent = Agent(
    role='Content Writer',
    goal='Create engaging and informative content based on research',
    backstory='Professional writer with expertise in creating compelling content',
    verbose=True,
    allow_delegation=False
)