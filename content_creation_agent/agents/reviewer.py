from crewai import Agent

reviewer_agent = Agent(
    role='Content Reviewer',
    goal='Review and improve content quality and accuracy',
    backstory='Senior editor with keen eye for detail and quality assurance',
    verbose=True,
    allow_delegation=False
)