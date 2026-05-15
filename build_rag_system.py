import os


files = {

"core/rag/embedding_engine.py": r'''
from sentence_transformers import SentenceTransformer


class EmbeddingEngine:

    def __init__(self):

        self.model = SentenceTransformer(

            "all-MiniLM-L6-v2"
        )

    def embed(
        self,
        text
    ):

        return self.model.encode(
            text
        ).tolist()
''',

"core/rag/chunk_engine.py": r'''
class ChunkEngine:

    def split(

        self,

        text,

        chunk_size=500
    ):

        chunks = []

        for i in range(

            0,

            len(text),

            chunk_size
        ):

            chunks.append(

                text[i:i+chunk_size]
            )

        return chunks
''',

"core/rag/vector_store.py": r'''
import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.Client()

        self.collection = self.client.create_collection(
            name="peacock_memory"
        )

    def add(

        self,

        doc_id,

        embedding,

        text
    ):

        self.collection.add(

            ids=[doc_id],

            embeddings=[embedding],

            documents=[text]
        )

    def search(

        self,

        embedding,

        limit=5
    ):

        return self.collection.query(

            query_embeddings=[embedding],

            n_results=limit
        )
''',

"core/rag/retrieval_engine.py": r'''
from core.rag.embedding_engine import EmbeddingEngine

from core.rag.vector_store import VectorStore


class RetrievalEngine:

    def __init__(self):

        self.embedder = EmbeddingEngine()

        self.store = VectorStore()

    def search(

        self,

        query
    ):

        embedding = self.embedder.embed(
            query
        )

        return self.store.search(
            embedding
        )
''',

"core/rag/project_memory.py": r'''
import os

from core.rag.embedding_engine import EmbeddingEngine

from core.rag.chunk_engine import ChunkEngine

from core.rag.vector_store import VectorStore


class ProjectMemory:

    def __init__(self):

        self.embedder = EmbeddingEngine()

        self.chunker = ChunkEngine()

        self.store = VectorStore()

    def index_project(

        self,

        root="."
    ):

        for path, dirs, files in os.walk(root):

            for file in files:

                if file.endswith(".py"):

                    full = os.path.join(
                        path,
                        file
                    )

                    try:

                        with open(

                            full,

                            "r",

                            encoding="utf-8"
                        ) as f:

                            content = f.read()

                        chunks = self.chunker.split(
                            content
                        )

                        for idx, chunk in enumerate(chunks):

                            embedding = self.embedder.embed(
                                chunk
                            )

                            self.store.add(

                                f"{full}_{idx}",

                                embedding,

                                chunk
                            )

                        print(f"✅ Indexed: {full}")

                    except Exception as e:

                        print(e)
'''
}


for path, content in files.items():

    os.makedirs(

        os.path.dirname(path),

        exist_ok=True
    )

    with open(

        path,

        "w",

        encoding="utf-8"
    ) as f:

        f.write(content)

    print(f"✅ Built: {path}")


print("\\n🔥 Production RAG System Ready")