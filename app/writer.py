from openai import OpenAI
from pathlib import Path

from app.config import OPEN_API_KEY, MODEL_NAME
from app.prompts import TAILORING_PROMPT
from app.models import TailoredOutput

client = OpenAI(api_key=OPEN_API_KEY)

def load_resume(resume_name: str) -> str:
    path = Path("data/resumes") / f"{resume_name}.txt"
    if not path.exists():
        raise FileNotFoundError(
            f"Resume file not found : {path}. "
            f"Pass only the resume file name without .txt"
        )
    
    with open(path, "r", encoding="utf-8") as file:
        return file.read().strip()

def tailor_materials(job_description: str, resume_name:str |None=None, resume_text:str | None=None ) -> TailoredOutput:
    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")
    
    if resume_text is None:
        if resume_name is None:
            raise ValueError("Provide either resume_name or resume_text.")
        resume_text = load_resume(resume_name)

    prompt = TAILORING_PROMPT.format(
        resume_text =resume_text,
        job_description = job_description,
    )

    try:

        response = client.responses.parse(
            model = MODEL_NAME,
            input = prompt,
            text_format=TailoredOutput,

        )
        return response.output_parsed
    except Exception as e:
        raise RuntimeError(f"Failed to tailor materials: {str(e)}")
    