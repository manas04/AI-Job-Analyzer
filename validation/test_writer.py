from app.parser import load_job_description_from_url
from app.scorer import analyze_job
from app.writer import tailor_materials

url = "https://boards.greenhouse.io/smithrx/jobs/8497991002"

job_text = load_job_description_from_url(url)
analysis = analyze_job(job_text)

print("\n=== JOB ANALYSIS ===\n")
print(analysis.model_dump_json(indent=2))

if analysis.should_apply:
    tailored = tailor_materials(job_text, "pricing_resume")

    print("\n=== TAILORED OUTPUT ===\n")
    print(tailored.model_dump_json(indent=2))
else:
    print("\nThis role is not a strong fit, so tailoring was skipped.")