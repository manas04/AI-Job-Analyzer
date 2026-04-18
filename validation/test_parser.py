from app.parser import load_job_description_from_file, load_job_description_from_url
from app.prompts import JOB_ANALYSIS_PROMPT

# print(" Testing File input...\n")

# try:
#     url = "https://boards.greenhouse.io/stripe/jobs/5673212"
#     job_text_url = load_job_description_from_url(url)

#     print("URL loaded successfully")
#     print(job_text_url[:500])
# except Exception as e:
#     print("URL test failed!",e)

print(JOB_ANALYSIS_PROMPT[:500])