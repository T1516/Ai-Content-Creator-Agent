from crewai import Task
from agents.researcher import researcher_agent
from agents.writer import writer_agent
from agents.reviewer import reviewer_agent

research_phase = Task(
    description='Research {topic} thoroughly including trends and statistics',
    expected_output='Detailed research report with key findings',
    agent=researcher_agent
)

writing_phase = Task(
    description='Write comprehensive article on {topic} using research data',
    expected_output='Complete article with introduction, body, and conclusion',
    agent=writer_agent,
    context=[research_phase]
)

review_phase = Task(
    description='Review and improve the article for final publication',
    expected_output='Polished, publication-ready content',
    agent=reviewer_agent,
    context=[research_phase, writing_phase]
)

all_tasks = [research_phase, writing_phase, review_phase]