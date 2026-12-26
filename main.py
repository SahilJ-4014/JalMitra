import sqlite3
import uuid
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="JalMitra Reports API")
DB = "reports.db"


class Report(BaseModel):
    area: str
    issueType: str
    description: str
    urgency: Literal["High", "Medium", "Low"]


def query(sql, args=()):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    try:
        with con:
            return [dict(row) for row in con.execute(sql, args).fetchall()]
    finally:
        con.close()


query("""CREATE TABLE IF NOT EXISTS reports (
    complaintId TEXT PRIMARY KEY, area TEXT, issueType TEXT,
    description TEXT, urgency TEXT, status TEXT)""")


@app.post("/reports")
def create_report(r: Report):
    cid = "JM-" + uuid.uuid4().hex[:8].upper()
    query("INSERT INTO reports VALUES (?, ?, ?, ?, ?, 'Pending')",
          (cid, r.area, r.issueType, r.description, r.urgency))
    return {"complaintId": cid, "status": "Pending"}


@app.get("/reports/{complaint_id}")
def get_report(complaint_id: str):
    rows = query("SELECT * FROM reports WHERE complaintId = ?",
                 (complaint_id.strip().upper(),))
    if not rows:
        raise HTTPException(404, "Complaint ID not found")
    return rows[0]
