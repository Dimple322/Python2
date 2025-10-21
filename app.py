import streamlit as st
import os
import time
from indexer import indexer
from rag import generate_answer
from config import DATA_DIR, STREAMLIT_TITLE, STREAMLIT_DESCRIPTION

# Создание необходимых директорий
os.makedirs(DATA_DIR, exist_ok=True)


def main():
    st.set_page_config(
        page_title=STREAMLIT_TITLE,
        page_icon="📚",
        layout="wide"
    )

    st.title(STREAMLIT_TITLE)
    st.markdown(STREAMLIT_DESCRIPTION)

    # Боковая панель
    with st.sidebar:
        st.header("⚙️ Настройки")

        # Индексация документов
        st.subheader("📚 Документы")
        if st.button("🔄 Переиндексировать все файлы"):
            with st.spinner("Индексирую документы..."):
                indexed_files, failed_files = indexer.index_all_documents(DATA_DIR)

                st.success(f"✅ Проиндексировано: {len(indexed_files)} файлов")
                if failed_files:
                    st.warning(f"⚠️ Ошибки: {len(failed_files)} файлов")

        if st.button("🧹 Очистить индекс"):
            if indexer.clear_index():
                st.success("Индекс очищен!")
            else:
                st.error("Ошибка очистки индекса")

        # Информация о файлах
        st.subheader("📁 Файлы в data/")
        files = [f for f in os.listdir(DATA_DIR) if os.path.isfile(os.path.join(DATA_DIR, f))]
        if files:
            for file in files:
                st.text(f"📄 {file}")
        else:
            st.info("Пока нет файлов")

        # Информация о системе
        st.subheader("ℹ️ Информация")
        st.markdown("""
        - Убедитесь, что Ollama запущен
        - Поместите файлы в папку `data/`
        - Нажмите "Переиндексировать" после добавления файлов
        """)

    # Основная область
    col1, col2 = st.columns([3, 2])

    with col1:
        st.header("💬 Задайте вопрос")
        question = st.text_area(
            "Введите ваш вопрос:",
            height=100,
            placeholder="Например: Какая стоимость отсыпки на дороге А3?"
        )

        if st.button("🔍 Найти ответ", type="primary", use_container_width=True):
            if question.strip():
                with st.spinner("Анализирую документы..."):
                    start_time = time.time()
                    answer = generate_answer(question)
                    end_time = time.time()

                    st.session_state.answer = answer
                    st.session_state.response_time = end_time - start_time
            else:
                st.warning("Пожалуйста, введите вопрос")

    with col2:
        st.header("📊 Результат")
        if "answer" in st.session_state:
            st.markdown(st.session_state.answer)
            st.caption(f"⏱️ Время ответа: {st.session_state.response_time:.2f} секунд")
        else:
            st.info("Задайте вопрос, чтобы получить ответ")


if __name__ == "__main__":
    main()