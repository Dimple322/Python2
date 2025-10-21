# llm.py
import os
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from config import PHI3_LOCAL_PATH, LLM_TEMPERATURE, LLM_TOP_P, LLM_MAX_NEW_TOKENS

# ----------------------------------------------------------------------
# 1️⃣ Загрузка модели один раз (при импорте модуля)
# ----------------------------------------------------------------------
if not os.path.isdir(PHI3_LOCAL_PATH):
    raise FileNotFoundError(
        f"Папка с моделью Phi‑3 не найдена: {PHI3_LOCAL_PATH}\n"
        "Укажите правильный путь в config.py (PHI3_LOCAL_PATH) "
        "или экспортируйте переменную окружения PHI3_LOCAL_PATH."
    )

print(f"🔧 Загрузка локальной модели Phi‑3 из {PHI3_LOCAL_PATH} …")

# Устройство — CUDA (GPU)
device = torch.device("cuda")
print(f"🖥️  Устройство для инференса: {device}")

# Для GPU используем float16 для экономии памяти
torch_dtype = torch.float16

# Загружаем токенизатор
tokenizer = AutoTokenizer.from_pretrained(PHI3_LOCAL_PATH, trust_remote_code=True)

# Загружаем модель НА GPU
print("⏳ Загружаю веса модели на GPU... (может занять 1-2 минуты)")
model = AutoModelForCausalLM.from_pretrained(
    PHI3_LOCAL_PATH,
    torch_dtype=torch_dtype,
    trust_remote_code=True,
).to(device)  # <--- Ключевая строка: явно отправляем на GPU

model.eval()   # гарантируем режим inference

# ----------------------------------------------------------------------
# 2️⃣ Функция запроса к модели
# ----------------------------------------------------------------------
def query_llm(prompt: str,
              max_new_tokens: int = LLM_MAX_NEW_TOKENS,
              temperature: float = LLM_TEMPERATURE,
              top_p: float = LLM_TOP_P) -> str:
    """
    Возвращает ответ модели Phi‑3 на переданный `prompt`.
    Параметры можно переопределять при вызове (необязательно).
    """
    # Токенизируем запрос
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True).to(device)

    # Генерация
    with torch.no_grad():
        generation_output = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            top_p=top_p,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id,
        )

    # Декодируем полученный токен‑стрим
    answer = tokenizer.decode(generation_output[0], skip_special_tokens=True)

    # Убираем оригинальный prompt из начала ответа (если модель его отразила)
    if answer.startswith(prompt):
        answer = answer[len(prompt):].strip()

    return answer