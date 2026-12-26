# JalMitra: AI Water Safety Assistant (SDG 6)

A chatbot prototype that records water problems, tracks them by complaint ID and answers water-quality questions.

- Live chat: https://vdk-viber-runtime-prod.bot.botpress.host/edge/?botId=2ae3fbb6-3d96-44d4-8f50-16df109d8ec0
- API docs: https://jalmitra-zhi8.onrender.com/docs

## How it works
Botpress agent -> FastAPI service -> SQLite

## Agent configuration (in Botpress)
- On a water problem: give short safety advice, collect details, set urgency (High for illness or contamination risk), save the report and return the ID.
- On a JM- ID: look up the status; say if it is not found.
- Tools: `POST /reports` and `GET /reports/{complaintId}`
- Knowledge: Jal Jeevan Mission WQMS Framework and the Joint Action SOP

## Run the API locally
    pip install -r requirements.txt
    uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs

## API
| Method | Path | Purpose |
|---|---|---|
| POST | /reports | Save a report (area, issueType, description, urgency) |
| GET | /reports/{complaint_id} | Get a report and its status |

## Limitations
No authentication, temporary storage on free hosting, no link to any authority. Use sample data only.
