import os
from datetime import date, timedelta

import gspread
from google.oauth2.service_account import Credentials

from app.config import GOOGLE_SHEET_ID
from app.models import JobAnalysis


SCOPES = ["https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",]

HEADERS = [
        "Company",
    "Role",
    "Location",
    "Fit Score",
    "Priority",
    "Should Apply",
    "Sponsorship Risk",
    "Top Skills",
    "Missing Skills",
    "Recommended Resume",
    "Reasoning",
    "Date Added",
    "Follow Up Date",
]


def get_sheet():
    print("Opening Gogle Shhet...")
    creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES,)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(GOOGLE_SHEET_ID).sheet1
    print("Opened sheet:", sheet.title)
    return sheet

def ensure_headers(sheet):
    print("Checking headers ...")
    first_row = sheet.row_values(1)
    print("Current first row: ", first_row)

    if first_row != HEADERS:
        print("Updating headers...")
        sheet.update("A1:M1",[HEADERS])
        print("Headers updated.")
    else:
        print("Headers already corrected")

def append_job_analysis(result: JobAnalysis):
    sheet = get_sheet()
    ensure_headers(sheet)
    follow_up_date = date.today() + timedelta(days=5)

    row = [
        result.company,
        result.role,
        result.location or "",
        result.fit_score,
        result.priority,
        str(result.should_apply),
        result.sponsorship_risk,
        ", ".join(result.top_skills),
        ", ".join(result.missing_skills),
        result.recommended_resume,
        result.reasoning,
        str(date.today()),
        str(follow_up_date),
    ]
    print("Appending row:")
    print(row)
    sheet.append_row(row)
    print("Row appended successfully")
