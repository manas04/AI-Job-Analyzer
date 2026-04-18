from app.parser import load_job_description_from_url
from app.scorer import analyze_job

url = "https://boards.greenhouse.io/affirm/jobs/4416825005"

job_text = load_job_description_from_url(url)
result = analyze_job(job_text)

print("\n=== JOB ANALYSIS ===\n")
print(result.model_dump_json(indent=2))