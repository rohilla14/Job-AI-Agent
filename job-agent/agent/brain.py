import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "gpt-4o-mini")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")


def _get_openrouter_headers():
    if not OPENROUTER_API_KEY:
        raise EnvironmentError("OPENROUTER_API_KEY is not set in the environment.")
    return {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }


def openrouter_chat(messages, model=OPENROUTER_MODEL, temperature=0.2, max_tokens=800):
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }

    response = requests.post(OPENROUTER_API_URL, headers=_get_openrouter_headers(), json=payload)
    response.raise_for_status()
    data = response.json()

    if not data.get("choices"):
        raise ValueError(f"OpenRouter returned no choices: {data}")

    return data["choices"][0]["message"]["content"]


def summarize_cv(cv_text: str) -> str:
    prompt = (
        "Read this CV and return a concise summary of the candidate profile, "
        "including primary skills, experience, target roles, and strengths. "
        "If useful, also suggest the best job categories to search for.

"
        f"CV:
{cv_text}"
    )

    messages = [
        {"role": "system", "content": "You are a job search assistant that reads CVs and summarizes candidate profiles."},
        {"role": "user", "content": prompt},
    ]

    return openrouter_chat(messages)


def find_jobs(profile_summary: str) -> str:
    prompt = (
        "Based on this candidate profile summary, suggest the best job search keywords, "
        "industries, and roles. Return your answer as a short, structured recommendation.

"
        f"Profile summary:
{profile_summary}"
    )

    messages = [
        {"role": "system", "content": "You are a job search assistant that recommends job search strategies."},
        {"role": "user", "content": prompt},
    ]

    return openrouter_chat(messages)


def prepare_application(job_description: str, profile_summary: str) -> str:
    prompt = (
        "Write a short cover letter or application pitch for this job opening, "
        "tailored to the candidate profile below.

"
        f"Candidate profile:
{profile_summary}

"
        f"Job description:
{job_description}"
    )

    messages = [
        {"role": "system", "content": "You are a job application assistant that writes tailored cover letters."},
        {"role": "user", "content": prompt},
    ]

    return openrouter_chat(messages)


def build_daily_report(profile_summary: str, job_recommendations: str, application_notes: str) -> str:
    prompt = (
        "Create a daily report summary for the job search agent. Include: "
        "what the CV profile is, what jobs were recommended, what applications were prepared, "
        "and next steps for tomorrow.

"
        f"Profile summary:
{profile_summary}

"
        f"Job recommendations:
{job_recommendations}

"
        f"Application notes:
{application_notes}"
    )

    messages = [
        {"role": "system", "content": "You are a report writer for a job search automation agent."},
        {"role": "user", "content": prompt},
    ]

    return openrouter_chat(messages)


def run_job_agent(cv_text: str):
    profile_summary = summarize_cv(cv_text)
    job_recommendations = find_jobs(profile_summary)
    application_notes = prepare_application(
        "Example job description placeholder", profile_summary
    )
    report = build_daily_report(profile_summary, job_recommendations, application_notes)

    return {
        "profile_summary": profile_summary,
        "job_recommendations": job_recommendations,
        "application_notes": application_notes,
        "daily_report": report,
    }


if __name__ == "__main__":
    example_cv = (
        "John Doe is a software engineer with 5 years of Python and AI development experience. "
        "He has built automation tools, web services, and data pipelines. "
        "He is seeking remote developer roles in AI, automation, or data engineering."
    )
    result = run_job_agent(example_cv)
    print("=== Profile Summary ===")
    print(result["profile_summary"])
    print("
=== Job Recommendations ===")
    print(result["job_recommendations"])
    print("
=== Application Notes ===")
    print(result["application_notes"])
    print("
=== Daily Report ===")
    print(result["daily_report"])
