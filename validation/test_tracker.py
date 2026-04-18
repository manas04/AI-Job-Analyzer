from app.parser import load_job_description_from_url
from app.scorer import analyze_job
from app.tracker import append_job_analysis

url = "https://boards.greenhouse.io/affirm/jobs/4416825005"

print("Loading job description...")
job_text = load_job_description_from_url(url)

print("Analyzing job ...")
result = analyze_job(job_text)

print("Sending result to tracker")
append_job_analysis(result)

print("Saved successfully to Google Sheets")