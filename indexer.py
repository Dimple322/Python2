import os
import chromadb
from sentence_transformers import SentenceTransformer
from parser import extract_text
from config import CHROMA_DB_PATH, EMBEDDING_MODEL


class DocumentIndexer:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL, device="cuda")
        self.client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        self.collection = self.client.get_or_create_collection("documents")

    def add_document(self, file_path):
        """Добавление документа в индекс"""
        try:
            text = extract_text(file_path)
            if text.strip():
                # Разбиваем текст на части для лучшего поиска
                chunks = self._chunk_text(text)

                for i, chunk in enumerate(chunks):
                    embedding = self.model.encode([chunk]).tolist()[0]
                    doc_id = f"{file_path}_{i}"

                    self.collection.add(
                        embeddings=[embedding],
                        documents=[chunk],
                        ids=[doc_id],
                        metadatas=[{"source": file_path, "chunk": i}]
                    )
                print(f"✅ Добавлен: {file_path}")
                return True
            else:
                print(f"⚠️  Пустой файл: {file_path}")
                return False
        except Exception as e:
            print(f"❌ Ошибка при добавлении {file_path}: {e}")
            return False

    def _chunk_text(self, text, chunk_size=1000, overlap=200):
        """Разбиение текста на части"""
        words = text.split()
        chunks = []

        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk)

        return chunks

    def index_all_documents(self, data_dir):
        """Индексация всех документов в директории"""
        indexed_files = []
        failed_files = []

        for filename in os.listdir(data_dir):
            file_path = os.path.join(data_dir, filename)
            if os.path.isfile(file_path):
                if self.add_document(file_path):
                    indexed_files.append(filename)
                else:
                    failed_files.append(filename)

        return indexed_files, failed_files

    def clear_index(self):
        """Очистка индекса"""
        try:
            self.client.delete_collection("documents")
            self.collection = self.client.get_or_create_collection("documents")
            print("🧹 Индекс очищен")
            return True
        except Exception as e:
            print(f"❌ Ошибка при очистке индекса: {e}")
            return False


# Глобальный экземпляр индексатора
indexer = DocumentIndexer()