from prometheus_client import Counter, Histogram

# Counter for student chat queries
CHAT_QUERIES_TOTAL = Counter(
    "edubot_chat_queries_total",
    "Total number of questions asked by students to EduBOT",
    ["subject", "class_level", "grounded_context_used", "status"]
)

# Histogram for Vector DB search latency
VECTOR_SEARCH_DURATION_SECONDS = Histogram(
    "edubot_vector_search_duration_seconds",
    "Duration of ChromaDB vector search in seconds",
    ["subject", "class_level"]
)

# Counter for PDF study materials uploaded
MATERIALS_UPLOADED_TOTAL = Counter(
    "edubot_materials_uploaded_total",
    "Total number of study material PDFs uploaded and vectorized",
    ["subject", "class_level", "status"]
)

# Counter for question papers uploaded by teachers
QUESTION_PAPERS_TOTAL = Counter(
    "edubot_question_papers_total",
    "Total number of question papers uploaded by teachers",
    ["subject", "class_level"]
)

# Counter for student answer sheet submissions
ANSWER_SUBMISSIONS_TOTAL = Counter(
    "edubot_answer_submissions_total",
    "Total number of student answer sheets submitted",
    ["paper_id"]
)

