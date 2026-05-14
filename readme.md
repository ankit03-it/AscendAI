# AscendAI 🚀
### AI Powered Placement Preparation Platform

> “Built from failure. Engineered for growth.”

AscendAI is a full-stack AI-driven placement preparation platform designed to help students prepare for:
- Aptitude rounds
- Technical rounds
- Coding assessments
- Resume screening
- HR interviews
- AI-assisted personalized preparation

Unlike generic test platforms, AscendAI focuses on:
- Weakness detection
- Adaptive improvement
- Personalized AI explanations
- Real interview simulation
- Placement readiness tracking

---

# 🎯 Vision

Most students fail placements not because they lack talent, but because:
- their preparation is fragmented,
- their weak areas are hidden,
- and no system deeply analyzes their mistakes.

AscendAI aims to become:
> A personalized AI mentor for placement preparation.

---

# 🛠 Tech Stack

## Frontend
- React
- TailwindCSS
- Axios
- React Router
- Recharts / Chart.js

## Backend
- Flask

## Database
- PostgreSQL

## AI / LLM
- Gemini API / OpenAI API
- Prompt Engineering
- LangChain (Later)

## Vector Database
- ChromaDB

## Cloud (Later Phase)
- AWS EC2
- AWS S3
- AWS RDS
- CloudFront

---

# 🧱 Development Roadmap

---

# 📌 PHASE 0 — FOUNDATION

## Goal
Set up clean project structure and workflow.

## Tasks
- Setup React frontend
- Setup Flask backend
- Connect PostgreSQL
- Configure folder structure
- Setup Git + GitHub
- Setup environment variables
- Create API testing workflow

## Learnings
- Project architecture
- Client-server communication
- API workflows
- Git workflow

---

# 🔐 STEP 1 — AUTHENTICATION SYSTEM

## Goal
Build secure authentication system.

## Frontend Pages
- Home
- Login
- Register
- Dashboard

## Backend Features
- Flask API setup
- PostgreSQL connection
- JWT Authentication
- Password hashing

## Database Schema

### Users Table

| Field | Type |
|---|---|
| id | Integer |
| name | String |
| email | String |
| password | String |
| target_company | String |
| created_at | Timestamp |

## Learnings
- JWT
- Protected routes
- Auth middleware
- Session handling

---

# 📝 STEP 2 — BASIC TEST ENGINE

## Goal
Create CBT-style aptitude platform.

## Features
- Select category
- Timer
- MCQ rendering
- Auto submit
- Score calculation

## Initial Categories
- Quantitative Aptitude
- Logical Reasoning
- Verbal Ability

## Database Schema

### Questions Table

| Field | Type |
|---|---|
| id | Integer |
| category | String |
| difficulty | String |
| question | Text |
| options | JSON |
| answer | String |
| explanation | Text |

### Tests Table

| Field | Type |
|---|---|
| id | Integer |
| user_id | Integer |
| score | Integer |
| total | Integer |
| time_taken | Integer |

### TestAnswers Table

| Field | Type |
|---|---|
| id | Integer |
| selected_answer | String |
| correct_wrong | Boolean |

## Important
⚠️ DO NOT use AI here initially.

Use:
- hardcoded questions
- imported datasets
- manual explanations

Focus on:
> Stability first.

---

# 📊 STEP 3 — ANALYTICS DASHBOARD

## Goal
Visualize strengths and weaknesses.

## Features
- Accuracy percentage
- Topic-wise performance
- Time analysis
- Weakest topics
- Strongest topics
- Recent attempts

## UI Components
- Charts
- Progress bars
- Performance cards
- Heatmaps (later)

## Learnings
- Data visualization
- Aggregation queries
- User analytics

---

# 🤖 STEP 4 — AI EXPLANATION ENGINE

## Goal
Provide intelligent mistake analysis.

## Workflow

Wrong answer →
Backend sends:
- question
- user answer
- correct answer

to LLM API.

LLM returns:
- conceptual explanation
- solving strategy
- shortcut/trick
- mistake prevention tip

## Tech
- Gemini API
- Prompt Engineering

## Important
⚠️ NO RAG yet.

Keep AI simple initially.

---

# 🧠 STEP 5 — WEAKNESS DETECTION SYSTEM

## Goal
Detect recurring patterns.

## Example
System detects:
- repeated probability mistakes
- slow speed-distance solving
- weak syllogism accuracy

## Database Schema

### WeaknessProfile Table

| Field | Type |
|---|---|
| user_id | Integer |
| topic | String |
| mistakes_count | Integer |
| avg_time | Float |
| confidence_score | Float |

## AI Output Example

> “Your biggest issue is solving percentage-chain problems under time pressure.”

This transforms the system from:
- test platform

to:
- intelligent mentor

---

# 🎯 STEP 6 — ADAPTIVE TEST GENERATION

## Goal
Generate personalized tests.

## Method A (Recommended First)
Question-bank filtering.

Example:
Weak in probability →
serve more probability questions.

## Method B (Later)
LLM-generated questions.

## Warning
⚠️ Avoid early AI question generation because of:
- hallucinations
- inconsistent quality
- incorrect answers

---

# 💻 STEP 7 — TECH ROUND MODULE

## Goal
Add technical assessment rounds.

## Categories
- DSA MCQ
- HTML/CSS/JS
- DBMS
- Computer Networks
- OOPs
- SQL

## Special Feature — SQL Playground

User writes SQL query →
Backend validates correctness.

This becomes a major project highlight.

---

# ⚔️ STEP 8 — CODING ROUND ENGINE

## Goal
Simulate coding assessments.

## Features
- Code editor
- Run code
- Hidden test cases
- Timer
- Submission system

## Tech
Use:
- Judge0 API

## Important
⚠️ Do NOT build compiler infrastructure manually.

---

# 📄 STEP 9 — RESUME ANALYZER

## Goal
AI-powered resume feedback.

## Workflow

Upload PDF →
Extract text →
LLM analyzes:
- ATS compatibility
- project quality
- vague wording
- keyword optimization
- grammar

## Outputs
- ATS Score
- Technical Depth Score
- Recruiter Impression Score

---

# 🎙 STEP 10 — AI INTERVIEWER

## Goal
Create realistic interview simulation.

## Modes
- HR Interview
- Technical Interview
- Hybrid Interview

## Workflow

Upload resume →
AI generates questions →
Interview session begins.

## Versions

### V1
- Text-based interview

### V2
- Voice-based interview

### V3
- Confidence/emotion analysis

## Tech
- Web Speech API
- Flask-SocketIO
- Gemini/OpenAI APIs

---

# 📚 STEP 11 — RAG INTEGRATION

## Goal
Ground AI responses using knowledge retrieval.

## Data Sources
- Aptitude concepts
- DSA notes
- HR answer patterns
- Company experiences
- Technical explanations

## Workflow

User asks/query triggered →
Relevant context retrieved →
LLM responds using retrieved context.

## Vector Database
- ChromaDB

## Result
Responses become:
- grounded
- contextual
- personalized

---

# 🧭 STEP 12 — PERSONALIZED PREP ROADMAP AI

## Goal
Generate dynamic preparation plans.

## Example Output

> Based on your performance:
> - Focus on probability
> - Revise DBMS normalization
> - Practice medium array questions
> - Improve HR confidence

This becomes:
> AI mentor mode.

---

# 🏢 STEP 13 — COMPANY-SPECIFIC EXAM SIMULATION

## Goal
Simulate real company patterns.

## Companies
- TCS
- Cognizant
- Accenture
- Wipro
- FAANG-lite

## Features
- Different timings
- Difficulty patterns
- Round structures
- Adaptive mock environments

This creates a powerful real-world placement narrative.

---

# ☁️ STEP 14 — AWS CLOUD INTEGRATION

## Goal
Deploy professionally.

## AWS Services

### AWS S3
- Resume storage

### AWS EC2
- Backend deployment

### AWS RDS
- PostgreSQL hosting

### CloudFront
- Frontend delivery

### AWS Lambda (Optional)
- Async AI tasks

## Important
⚠️ Do not “learn AWS” theoretically.

Deploy AscendAI using AWS.

That is the real learning.

---

# ✨ STEP 15 — PRODUCTION POLISH

## Goal
Make the project recruiter-level.

## Add
- Loading states
- Dark mode
- Mobile responsiveness
- Retry systems
- Caching
- Logging
- Rate limiting
- Error boundaries
- Smooth animations

---

# 🚀 STEP 16 — FINAL DEPLOYMENT

## Deployment Architecture

### Frontend
- [Vercel](https://vercel.com?utm_source=chatgpt.com)

### Backend
- [Amazon Web Services](https://aws.amazon.com?utm_source=chatgpt.com) EC2

### Database
- AWS RDS PostgreSQL

### Vector DB
- ChromaDB / Pinecone

---

# 📘 STEP 17 — DOCUMENTATION (CRITICAL)

Most students skip this.

⚠️ Do NOT skip this.

## Create
- Architecture diagram
- API documentation
- Database schema
- Screenshots
- Demo video
- GitHub README
- Setup guide
- Feature roadmap

This is what separates:
- coders

from:
- engineers.

---

# 🔥 Final Philosophy

AscendAI is not just a placement project.

It is:
- a proof of growth,
- a proof of engineering discipline,
- and a system born from real failure analysis.

The rejection that started this project is not the end of the story.

It is the origin point.

---

# 🧑‍💻 Author

Built by someone who lost once,
and decided to build something strong enough
to make that loss meaningful.