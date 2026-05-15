import os


files = {

"core/context/file_memory.py": r'''
class FileMemory:

    def __init__(self):

        self.memory = {}

    def save(
        self,
        path,
        content
    ):

        self.memory[path] = content

    def get(
        self,
        path
    ):

        return self.memory.get(path)

    def all_files(self):

        return list(
            self.memory.keys()
        )
''',

"core/context/context_ranker.py": r'''
class ContextRanker:

    def rank(
        self,
        user_input,
        files
    ):

        ranked = []

        for file in files:

            score = 0

            if "main" in file:

                score += 5

            if ".py" in file:

                score += 3

            ranked.append(
                (file, score)
            )

        ranked.sort(

            key=lambda x: x[1],

            reverse=True
        )

        return ranked
''',

"core/context/context_window.py": r'''
class ContextWindow:

    def build(
        self,
        ranked_files,
        limit=5
    ):

        return ranked_files[:limit]
''',

"core/context/project_summarizer.py": r'''
class ProjectSummarizer:

    def summarize(
        self,
        indexed_files
    ):

        summary = []

        for item in indexed_files:

            summary.append(

                f"""
                File:
                {item['path']}

                Functions:
                {item.get('functions', [])}

                Classes:
                {item.get('classes', [])}
                """
            )

        return "\\n".join(summary)
''',

"core/context/retrieval_engine.py": r'''
class RetrievalEngine:

    def retrieve(
        self,
        user_input,
        indexed_files
    ):

        results = []

        for item in indexed_files:

            path = item["path"]

            if "main" in path:

                results.append(item)

        return results
''',

"core/context/vector_memory.py": r'''
class VectorMemory:

    def __init__(self):

        self.vectors = []

    def add(
        self,
        text
    ):

        self.vectors.append(text)

    def search(
        self,
        query
    ):

        results = []

        for item in self.vectors:

            if query.lower() in item.lower():

                results.append(item)

        return results
''',

"core/context/context_orchestrator.py": r'''
from core.context.file_memory import FileMemory

from core.context.context_ranker import ContextRanker

from core.context.context_window import ContextWindow

from core.context.project_summarizer import ProjectSummarizer

from core.context.retrieval_engine import RetrievalEngine

from core.context.vector_memory import VectorMemory


class ContextOrchestrator:

    def __init__(self):

        self.memory = FileMemory()

        self.ranker = ContextRanker()

        self.window = ContextWindow()

        self.summarizer = ProjectSummarizer()

        self.retrieval = RetrievalEngine()

        self.vector = VectorMemory()

    def build_context(
        self,
        user_input,
        indexed_files
    ):

        ranked = self.ranker.rank(

            user_input,

            [x["path"] for x in indexed_files]
        )

        window = self.window.build(
            ranked
        )

        retrieved = self.retrieval.retrieve(

            user_input,

            indexed_files
        )

        summary = self.summarizer.summarize(
            retrieved
        )

        self.vector.add(summary)

        memory = self.vector.search(
            user_input
        )

        return {

            "window":
            window,

            "summary":
            summary,

            "memory":
            memory
        }
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:

        f.write(content)

    print(f"✅ Built: {path}")


print("\\n🔥 Long Context System Ready")