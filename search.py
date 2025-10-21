from indexer import indexer
from config import TOP_K_RESULTS


def search_documents(query):
    """Поиск документов по запросу"""
    try:
        query_embedding = indexer.model.encode([query]).tolist()[0]
        results = indexer.collection.query(
            query_embeddings=[query_embedding],
            n_results=TOP_K_RESULTS
        )

        # Извлекаем документы и метаданные
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        # Объединяем результаты
        search_results = []
        for doc, meta in zip(documents, metadatas):
            search_results.append({
                "text": doc,
                "source": meta.get("source", "unknown"),
                "chunk": meta.get("chunk", 0)
            })

        return search_results

    except Exception as e:
        print(f"❌ Ошибка поиска: {e}")
        return []


def get_all_documents():
    """Получение всех документов из индекса"""
    try:
        results = indexer.collection.get()
        documents = results.get("documents", [])
        metadatas = results.get("metadatas", [])

        all_docs = []
        for doc, meta in zip(documents, metadatas):
            all_docs.append({
                "text": doc,
                "source": meta.get("source", "unknown")
            })

        return all_docs
    except Exception as e:
        print(f"❌ Ошибка получения документов: {e}")
        return []