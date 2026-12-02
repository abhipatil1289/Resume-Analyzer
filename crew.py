from crewai import Crew, Process
from crewai import Agent,LLM,Task,Crew

from agents import create_agents
from tasks import create_tasks


def analyze_resume(resume, job_description):

    agents = create_agents()

    tasks = create_tasks(agents)

    resume_crew = Crew(
        agents=list(agents),
        tasks=tasks,
        process=Process.sequential,
        verbose=True
    )

    result = resume_crew.kickoff(
        inputs={
            "resume": resume,
            "job_description": job_description
        }
    )

    return result.raw