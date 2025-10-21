# config.py

import os

# -------------------------------------------------
# ──────── ПАРАМЕТРЫ ПРОЕКТА ───────────────────────
# -------------------------------------------------
# Папки
DATA_DIR = "data"
CHROMA_DB_PATH = "chroma_db"
EXAMPLES_DIR = "examples"

# Модели
EMBEDDING_MODEL = "all-MiniLM-L12-v2"

# Путь к локальной копии Phi‑3 (директория, где лежат *.bin, tokenizer.json и т.п.)
PHI3_LOCAL_PATH = os.getenv("PHI3_LOCAL_PATH", "./phi3-mini-4k-instruct")

# Параметры LLM
LLM_TEMPERATURE = 0.2
LLM_TOP_P = 0.9
LLM_MAX_NEW_TOKENS = 1024   # можно менять в зависимости от памяти

# RAG параметры
TOP_K_RESULTS = 5
MAX_CONTEXT_LENGTH = 4000   # символов, передаваемых модели

# Streamlit UI
STREAMLIT_TITLE = "🔐 Локальный аналитик документов"
STREAMLIT_DESCRIPTION = "Задайте вопрос – получите ответ только из ваших файлов"