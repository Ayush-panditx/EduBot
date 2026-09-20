# Edu-BOT: AI-Powered Educational Assistant & Learning Management System

Edu-BOT is a syllabus-constrained AI tutor, interactive examination platform, and complete Learning Management System (LMS). It combines Retrieval-Augmented Generation (RAG) powered by Google Gemini and ChromaDB with role-based portals for **Students**, **Teachers**, and **Administrators**, comprehensive assessment workflows, continuous Prometheus/Grafana observability, and Data Version Control (DVC).

---

## 🌟 Key Features

### 🎓 Student Portal (`/student`)
- **Syllabus-Constrained AI Tutor**: Instant, step-by-step academic explanations strictly grounded in uploaded textbooks (Classes 6–12). Off-syllabus questions are politely declined.
- **Subject-Specific Learning**: Switch seamlessly between subjects (Science, Mathematics, English, Hindi, Social Science, Sanskrit).
- **Interactive MCQ Quizzes**: Take class- and subject-specific multiple-choice quizzes with instant grading and score summaries.
- **Descriptive Question Papers**: View and download teacher-uploaded exam question papers (PDFs) and submit handwritten or typed answer sheets (PDFs).
- **Grades & Feedback**: Review grades, marks, and detailed evaluation comments awarded by teachers.
- **Chat History**: Review personal past academic conversations with the AI tutor.
- **Support Tickets**: Directly raise doubts and support queries to assigned subject teachers.

### 👩‍🏫 Teacher Portal (`/teacher`)
- **MCQ Quiz Creator & Manager**: Create, edit, and delete multiple-choice quizzes with dynamic questions, options, and answer keys.
- **Question Paper Uploads**: Upload descriptive term/unit test question paper PDFs for specific classes and subjects.
- **Answer Sheet Evaluation & Grading**: Download student answer sheets, assign marks, and provide qualitative feedback.
- **Student Performance Analytics**: Consolidated view of MCQ quiz scores and descriptive exam grades, with class/student filters and the ability to delete outdated performance records.
- **Student Chat Oversight**: Audit what queries students are submitting to the AI tutor and verify syllabus compliance.
- **Helpdesk & Doubt Resolution**: Review and reply to student support tickets in real-time.

### 🛡️ Admin Portal (`/admin`)
- **System Overview & Metrics**: Live counters for total registered users, students, teachers, study materials, quizzes, and system health.
- **User Management (CRUD)**: Create, view, edit credentials/roles, and delete student and teacher accounts.
- **PDF & Vector DB Management**:
  - Upload official curriculum textbooks (PDFs).
  - Automated chunking and local vector embedding generation into ChromaDB.
  - View chunk counts, active vector status, and delete obsolete materials.
  - **Dynamic Sync & Refresh**: One-click active synchronization button that scans both disk (`backend/uploads/`) and ChromaDB to ensure MongoDB stays 100% consistent.
- **Ticket Administration**: Monitor institution-wide support interactions.

---

## 🏗️ Architecture Stack

| Layer | Technology | Port | Purpose |
| :--- | :--- | :--- | :--- |
| **Frontend** | Next.js 16 (React 19, Tailwind CSS) | `3000` | Responsive web portals for Students, Teachers, and Admins |
| **Backend** | FastAPI (Python 3.11 / 3.12) | `8000` | High-performance REST API, auth, and RAG orchestration |
| **Database** | MongoDB | `27017` | Users, quizzes, submissions, support tickets, metadata |
| **Vector DB** | ChromaDB + SentenceTransformers | Local | Local semantic search using `all-MiniLM-L6-v2` embeddings |
| **AI LLM** | Google Gemini (`gemini-3.6-flash`) | Cloud API | Primary generative tutor with resilient fallback hierarchy |
| **Monitoring** | Prometheus | `9090` | Time-series scraper for API latency and AI query metrics |
| **Dashboards** | Grafana | `3001` | Pre-provisioned visual dashboards for traffic and model stats |
| **Data Versioning** | DVC (Data Version Control) | Local | Version control for large PDF files and ChromaDB vector indexes |

---

## 🤖 AI & RAG Pipeline Architecture

```
[Student Query] ──► [FastAPI /api/chat/ask]
                           │
                           ▼
              [SentenceTransformer: all-MiniLM-L6-v2]
                           │
                           ▼
                  [ChromaDB Vector Search]
             (Find top chunks for Class & Subject)
                           │
                           ▼
            [Strict Syllabus Guardrail Prompt]
                           │
                           ▼
            [Resilient Gemini Generation Chain]
              1. gemini-3.6-flash (Primary)
              2. gemini-3.5-flash (Fallback 1)
              3. gemini-3.8-flash (Fallback 2)
                           │
                           ▼
                  [Structured Response] ──► [Student UI]
```

- **Resilience Engine**: Built-in automatic retry and exponential backoff handling for HTTP `503 Service Unavailable` and `429 Rate Limit` spikes.
- **Anti-Hallucination Guardrails**: Prompts are constrained to context retrieved from the verified textbook chunks stored in ChromaDB.

---

## 🔑 Default Credentials & Demo Accounts

The database can be seeded with initial accounts by running `python backend/seed_users.py`:

| Role | Email | Password | Access Path |
| :--- | :--- | :--- | :--- |
| **Admin** | `admin@edubot.com` | `password123` | `/admin` |
| **Teacher** | `teacher@edubot.com` | `password123` | `/teacher` |
| **Student** | `student@edubot.com` | `password123` | `/student` |

---

## ⚙️ Environment Configuration

Create a `.env` file in the `backend/` directory:

```env
# Database & Authentication
MONGODB_URI="mongodb://localhost:27017"
DB_NAME="edubot"
SECRET_KEY="your_super_secret_jwt_key_here"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Google Gemini API
GEMINI_API_KEY="your_google_gemini_api_key"

# CORS Configuration
CORS_ORIGINS="http://localhost:3000"
```

---

## 🚀 Getting Started

### Option A: Running with Docker (Recommended for Full Stack)

Run the entire multi-container environment (Frontend, Backend, MongoDB, Prometheus, Grafana) with a single command:

```bash
docker compose up -d
```

#### Access Points:
- **Frontend App:** [http://localhost:3000](http://localhost:3000)
- **FastAPI Interactive Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Prometheus UI:** [http://localhost:9090](http://localhost:9090)
- **Grafana Dashboards:** [http://localhost:3001](http://localhost:3001) *(User: `admin` / Password: `admin`)*

To stop all services:
```bash
docker compose down
```

---

### Option B: Local Development (Native Windows / Linux / macOS)

#### Prerequisites
- Node.js 18+ and npm
- Python 3.11+
- MongoDB Community Server running locally on port `27017`

#### 1. Start MongoDB
Ensure your local MongoDB service is running:
```powershell
# Windows Service
net start MongoDB
```

#### 2. Backend Setup
```powershell
cd backend

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1   # On Linux/macOS: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Seed default demo users (Admin, Teacher, Student)
python seed_users.py

# Start FastAPI server with live reload
uvicorn main:app --reload --port 8000
```

#### 3. Frontend Setup
```powershell
# In project root
npm install
npm run dev
```

#### 4. Quick Launch via Script
On Windows, you can also double-click **`start.bat`** in the project root to automatically launch both the FastAPI backend and Next.js frontend concurrently.

---

## 📡 API Reference Overview

The backend provides complete interactive Swagger documentation at `http://localhost:8000/docs`.

### Authentication (`/api/auth`)
- `POST /api/auth/login` — Authenticate and receive JWT access token.
- `GET /api/auth/me` — Get profile of currently authenticated user.

### AI Chatbot & RAG (`/api/chat`)
- `POST /api/chat/ask` — Ask syllabus-constrained question (Students).
- `GET /api/chat/history` — Fetch personal chat history (Students).
- `GET /api/chat/teacher/history` — Review student query logs by class and student ID (Teachers).

### Study Materials & Vector DB (`/api/materials`)
- `POST /api/materials/upload` — Upload PDF textbook, chunk, and index in ChromaDB (Admin).
- `GET /api/materials/` — List indexed materials (`?sync=true` forces active disk & Chroma sync).
- `GET /api/materials/student` — List downloadable textbooks by class and subject (Students).
- `DELETE /api/materials/{id}` — Delete textbook from MongoDB, ChromaDB, and disk (Admin).

### Assessments & Examinations (`/api/assessments`)
- `POST /api/assessments/quiz` — Create a new MCQ quiz (Teachers).
- `GET /api/assessments/quiz` — List quizzes for a class & subject.
- `POST /api/assessments/quiz/{id}/submit` — Submit quiz answers & get instant score (Students).
- `POST /api/assessments/paper` — Upload a question paper PDF (Teachers).
- `GET /api/assessments/paper` — Retrieve question papers.
- `POST /api/assessments/paper/{id}/submit` — Submit student answer sheet PDF (Students).
- `GET /api/assessments/paper-submissions` — View answer sheets pending review (Teachers).
- `POST /api/assessments/grade` — Grade an answer sheet with marks and feedback (Teachers).
- `GET /api/assessments/performance` — Retrieve student performance records.
- `DELETE /api/assessments/performance/{type}/{id}` — Delete a quiz or paper submission (Teachers).

### Support Tickets (`/api/support`)
- `POST /api/support/` — Raise doubt or support ticket (Students).
- `GET /api/support/` — List tickets for current user (Students / Teachers).
- `POST /api/support/{id}/reply` — Reply to or resolve a ticket.

### Admin Operations (`/api/admin`)
- `GET /api/admin/stats` — Summary counts (users, materials, quizzes).
- `GET /api/admin/users` — List all registered users.
- `POST /api/admin/users` — Create student or teacher account.
- `PUT /api/admin/users/{id}` — Edit user details and reset passwords.
- `DELETE /api/admin/users/{id}` — Delete user account.

---

## 📊 Prometheus & Grafana Monitoring

1. **Prometheus Metrics Endpoint:**
   FastAPI exposes real-time instrumentation at `http://localhost:8000/metrics`.

2. **Custom AI & LMS Metrics Tracked:**
   - `edubot_chat_queries_total`: Count of questions answered vs restricted out-of-syllabus.
   - `edubot_vector_search_duration_seconds`: Histogram of ChromaDB vector retrieval latency.
   - `edubot_materials_uploaded_total`: Document processing and vectorization throughput.

3. **Pre-configured Grafana Dashboard:**
   Located at `http://localhost:3001` with dashboards for:
   - Request rates, HTTP status distribution (2xx / 4xx / 5xx), and error ratios.
   - Latency distributions (P50, P95, P99).
   - Questions asked by Class Level and Subject.
   - ChromaDB semantic retrieval speeds.

---

## 📦 Data Version Control (DVC)

Large binaries, textbooks, student answer sheet PDFs, and ChromaDB vector embeddings are decoupled from Git using DVC.

### Tracked Artifacts:
- `backend/uploads/`: Textbooks, question papers, and answer sheets.
- `backend/chroma_db/`: Persistent vector embeddings and metadata.

### Common DVC Commands:
```powershell
# Check tracked status
.\backend\venv\Scripts\dvc.exe status

# Track modified or new files
.\backend\venv\Scripts\dvc.exe add backend/uploads
.\backend\venv\Scripts\dvc.exe add backend/chroma_db

# Commit changes to DVC
git add backend/uploads.dvc backend/chroma_db.dvc .dvc/
git commit -m "chore: update datasets and vector indexes"

# Push/pull to remote storage
.\backend\venv\Scripts\dvc.exe push
.\backend\venv\Scripts\dvc.exe pull
```

---

## 🛠️ Project Structure

```
Edu-BOT/
├── backend/
│   ├── routes/
│   │   ├── admin_routes.py        # User management and platform statistics
│   │   ├── assessment_routes.py   # Quizzes, exams, answer sheet upload & grading
│   │   ├── auth_routes.py         # Login and profile endpoints
│   │   ├── chat_routes.py         # RAG pipeline with Gemini & ChromaDB
│   │   ├── material_routes.py     # PDF ingestion, chunking & sync
│   │   └── support_routes.py      # Helpdesk doubt tickets
│   ├── auth.py                    # JWT creation and password hashing (bcrypt)
│   ├── database.py                # Async MongoDB connection (Motor)
│   ├── main.py                    # FastAPI application initialization
│   ├── metrics.py                 # Prometheus custom metric definitions
│   ├── models.py                  # Pydantic schemas
│   ├── seed_users.py              # Script to seed default demo accounts
│   ├── requirements.txt           # Python backend dependencies
│   ├── chroma_db/                 # ChromaDB persistent vector database (DVC tracked)
│   └── uploads/                   # Uploaded PDFs, papers & answers (DVC tracked)
├── src/
│   └── app/
│       ├── admin/page.tsx         # Admin dashboard (Users, PDFs, Stats)
│       ├── login/page.tsx         # Role-aware login page
│       ├── student/page.tsx       # Student dashboard (AI Tutor, Quizzes, Papers)
│       ├── teacher/page.tsx       # Teacher dashboard (Grading, Analytics, Quizzes)
│       └── page.tsx               # Homepage and navigation entry point
├── docker-compose.yml             # Orchestration for full multi-service stack
├── Dockerfile.frontend            # Container build for Next.js app
├── prometheus/                    # Prometheus scraper configuration
├── grafana/                       # Pre-provisioned Grafana dashboards & datasources
├── start.bat                      # Windows quick-launch script
└── README.md                      # Project documentation
```

---

## 📝 License

This project is developed for educational and demonstration purposes.
