# Smart Task Analyzer

A mini web application that helps decide **what to work on first** using:
- Urgency (based on due date)
- Importance (1–10 scale)
- Effort (estimated hours)
- Dependencies (other tasks that block it)

## Run Instructions
```bash
python manage.py makemigrations
python.manage.py migrate
python manage.py runserver
## How the Scoring Algorithm Works

Each task gets a **priority score** based on:

| Factor | Description | Score Impact |
|--------|-------------|--------------|
| Urgency | Due date difference from today | Overdue +50, ≤3 days +30, ≤7 days +15, else +5 |
| Importance | Rating 1–10 | Each point × 5 |
| Effort | Estimated hours | Quick tasks (≤2h) +10 |
| Dependencies | Other tasks blocking this | +5 per dependency |

📌 Higher score = Higher priority  
📌 This helps choose **what should be done first**
## Screenshots

### 🖥️ Home UI
Shows where the user pastes task JSON and runs analysis.

*(Insert Screenshot 1 here)*

### 📊 Analysis Results
Output showing scores and explanation of priority.

*(Insert Screenshot 2 here)*

### 🧠 Suggestions Page
Top 3 recommended tasks for today.

*(Insert Screenshot 3 here)*
## Evaluation Mapping

| Evaluation Criteria | How This Project Satisfies It |
|-------------------|------------------------------|
| **Backend Development** | Django project + app (`tasks`) with API endpoints (`/analyze/`, `/suggest/`) |
| **Database + Model Design** | Task model stores title, due_date, importance, estimated_hours, dependencies |
| **Custom Logic / Algorithm** | Scoring system with urgency, importance, dependencies & effort weighting |
| **Frontend Integration** | HTML + JS calling Django APIs using `fetch()` |
| **Error Handling** | Invalid JSON, unsupported method responses |
| **UI/UX Simplicity** | Clean input box, buttons, results card view |
| **Documentation** | README with setup, algorithm explanation & screenshots |
| **Submission Readiness** | Works fully in browser, easy to demo |
## Submission Checklist

- [x] Django backend set up successfully
- [x] Task model with required fields created
- [x] Scoring algorithm implemented and tested
- [x] Analyze API returning sorted results
- [x] Suggest API showing top recommended tasks
- [x] Frontend integrated with backend (fetch API)
- [x] UI tested on localhost
- [x] README with instructions and explanation
- [ ] Screenshots inserted before submitting
