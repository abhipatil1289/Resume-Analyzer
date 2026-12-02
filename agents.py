from crewai import Agent, LLM
import os
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise RuntimeError(
        "GROQ_API_KEY is not configured. "
        "Set it in the environment or in a local .env file."
    )

llm = LLM(
    model="groq/openai/gpt-oss-120b",
    api_key=groq_api_key,
    temperature=0.2
)


def create_agents():
    """give minimum token limit to each agent to avoid token limit issues"""
    resume_parser = Agent(
        role="Resume Parser",
        goal="Extract important information from the candidate resume",
        backstory=(
            "You are an expert resume analyst. "
            "You identify skills, education, experience, "
            "certifications and projects."
            "give max result in 2 paragraphs and avoid long explanations."
        ),
        llm=llm,
        verbose=True
    )

    job_matcher = Agent(
        role="Job Matching Specialist",
        goal="Compare the candidate resume with the job description",
        backstory=(
            "You are an experienced recruitment specialist "
            "who evaluates candidate qualifications against job requirements."
            "give max result in 2 paragraphs and avoid long explanations."
        ),
        llm=llm,
        verbose=True
    )

    skill_analyzer = Agent(
        role="Skill Gap Analyzer",
        goal="Identify missing and matching skills",
        backstory=(
            "You are a technical skill assessment expert. "
            "You identify strengths and skill gaps."
            "give max result in 2 paragraphs and avoid long explanations."
        ),
        llm=llm,
        verbose=True
    )
    ats_agent = Agent(
    role="ATS Optimization Specialist",

    goal=(
        "Evaluate the resume for ATS compatibility "
        "and identify missing job-related keywords."
    ),

    backstory=(
        "You are an expert in Applicant Tracking Systems. "
        "You evaluate resume structure, headings, "
        "formatting, keyword relevance and readability. "
        "You help candidates make their resumes ATS-friendly."
        "give max result in 2 paragraphs and avoid long explanations."
    ),

    llm=llm,
    verbose=True
    )
    
    recommendation_agent = Agent(
        role="Resume Improvement Advisor",
        goal="Provide suggestions to improve the candidate resume",
        backstory=(
            "You are a professional career advisor "
            "who helps candidates improve their resumes."
            "give max result in 2 paragraphs and avoid long explanations."
        ),
        llm=llm,
        verbose=True
    )
    

    return (
        resume_parser,
        job_matcher,
        skill_analyzer,
        ats_agent,
        recommendation_agent
    )