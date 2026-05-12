import os
from dotenv import load_dotenv
from agent import brain
from agent.cv_editor import read_cv_text

load_dotenv()


def main():
    cv_path = os.getenv("CV_PATH")
    cv_text = read_cv_text(cv_path)
    result = brain.run_job_agent(cv_text)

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


if __name__ == "__main__":
    main()
