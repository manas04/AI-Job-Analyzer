from openai import OpenAI # imports OpenAI Python SDK
from app.config import OPEN_API_KEY, MODEL_NAME # pulls API key and model name from config.py file which is reading from .env
from app.prompts import JOB_ANALYSIS_PROMPT # getting the prompt from prompts.py
from app.models import JobAnalysis # this tells model what structure to return

client = OpenAI(api_key=OPEN_API_KEY) #initialise the API connection

def analyze_job(job_description :str) -> JobAnalysis: # takes job_description as text and return JobAnalysis object
    prompt = JOB_ANALYSIS_PROMPT.format(job_description=job_description)
    response = client.responses.parse(
        model = MODEL_NAME,
        input = prompt,
        text_format = JobAnalysis,

    )
    return response.output_parsed




