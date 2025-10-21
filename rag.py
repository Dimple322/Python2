from search import search_documents
from llm import query_llm
from config import MAX_CONTEXT_LENGTH


def generate_answer(question):
    """Генерация ответа на вопрос с использованием RAG"""

    # 1. Поиск релевантных документов
    search_results = search_documents(question)

    if not search_results:
        return "Не найдено релевантных документов по вашему запросу."

    # 2. Подготовка контекста
    context_parts = []
    sources = set()

    total_length = 0
    for result in search_results:
        text = result["text"]
        source = result["source"]

        # Проверяем длину контекста
        if total_length + len(text) > MAX_CONTEXT_LENGTH:
            # Обрезаем текст, если превышает лимит
            remaining_chars = MAX_CONTEXT_LENGTH - total_length
            if remaining_chars > 100:  # Минимальная длина фрагмента
                text = text[:remaining_chars] + "..."
            else:
                break

        context_parts.append(f"Источник: {source}\n{text}")
        sources.add(source)
        total_length += len(text) + 50  # +50 для разделителей

    context = "\n\n---\n\n".join(context_parts)

    # 3. Формирование промпта
    prompt = f"""Ты - профессиональный аналитик, который работает только с предоставленными документами.
Твоя задача - ответить на вопрос пользователя, используя только информацию из документов ниже.
Не выдумывай информацию, не используй общие знания.
Если в документах нет нужной информации, честно скажи "Не найдено".

Отвечай кратко, структурированно.
Если есть числа, даты, таблицы - включай их в ответ в формате Markdown.
Используй заголовки и списки для лучшей читаемости.

Вопрос пользователя: {question}

Документы:
{context}

Ответ:"""

    # 4. Получение ответа от LLM
    answer = query_llm(prompt)

    # 5. Добавление информации об источниках
    if sources:
        sources_list = "\n".join([f"- {source}" for source in sources])
        answer_with_sources = f"{answer}\n\n📚 **Источники:**\n{sources_list}"
        return answer_with_sources

    return answer