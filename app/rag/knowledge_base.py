from pathlib import Path

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.docstore.document import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from app.core.config import get_settings


class KnowledgeBase:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.index_path = Path(self.settings.rag_index_path)
        self.knowledge_path = Path(self.settings.knowledge_path)
        self.vectorstore: FAISS | None = None

    def _load_docs(self) -> list[Document]:
        docs: list[Document] = []
        if not self.knowledge_path.exists():
            return docs
        for file_path in self.knowledge_path.glob("*.md"):
            content = file_path.read_text(encoding="utf-8")
            docs.append(Document(page_content=content, metadata={"source": str(file_path)}))
        return docs

    def reindex(self) -> None:
        if not self.settings.openai_api_key:
            self.vectorstore = None
            return
        docs = self._load_docs()
        if not docs:
            self.vectorstore = None
            return
        splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=80)
        chunks = splitter.split_documents(docs)
        embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        self.vectorstore = FAISS.from_documents(chunks, embeddings)
        self.index_path.mkdir(parents=True, exist_ok=True)
        self.vectorstore.save_local(str(self.index_path))

    def ensure_loaded(self) -> None:
        if self.vectorstore is not None:
            return
        if not self.settings.openai_api_key:
            return
        faiss_file = self.index_path / "index.faiss"
        if faiss_file.exists():
            embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
            self.vectorstore = FAISS.load_local(
                str(self.index_path),
                embeddings,
                allow_dangerous_deserialization=True,
            )
            return
        self.reindex()

    def search(self, query: str, k: int = 3) -> list[dict]:
        self.ensure_loaded()
        if self.vectorstore is None:
            return []
        results = self.vectorstore.similarity_search(query, k=k)
        return [
            {
                "content": doc.page_content[:240],
                "source": doc.metadata.get("source", ""),
            }
            for doc in results
        ]
