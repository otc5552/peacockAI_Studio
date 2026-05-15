from core.rag.project_memory import ProjectMemory

from core.rag.retrieval_engine import RetrievalEngine


memory = ProjectMemory()

memory.index_project()


retriever = RetrievalEngine()


results = retriever.search(

    "files related to runtime kernel"
)


print(results)