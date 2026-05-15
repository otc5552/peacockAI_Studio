import os


files = {

"core/providers/base_provider.py": r'''
class BaseProvider:

    def generate(
        self,
        prompt
    ):
        raise NotImplementedError
''',

"core/providers/ollama_provider.py": r'''
from core.providers.base_provider import BaseProvider

from core.models.ollama_client import OllamaClient


class OllamaProvider(BaseProvider):

    def __init__(self):

        self.client = OllamaClient()

    def generate(
        self,
        prompt,
        model="qwen2.5-coder:14b"
    ):

        return self.client.generate(
            model,
            prompt
        )
''',

"core/providers/provider_manager.py": r'''
from core.providers.ollama_provider import OllamaProvider


class ProviderManager:

    def __init__(self):

        self.providers = {

            "ollama":
            OllamaProvider()
        }

        self.active_provider = "ollama"

    def set_provider(
        self,
        name
    ):

        if name in self.providers:

            self.active_provider = name

    def generate(
        self,
        prompt
    ):

        provider = self.providers[
            self.active_provider
        ]

        return provider.generate(
            prompt
        )
''',

"core/graph/file_graph.py": r'''
import os


class FileGraph:

    def build(
        self,
        workspace="workspace"
    ):

        graph = {}

        for root, dirs, files in os.walk(workspace):

            for file in files:

                path = os.path.join(root, file)

                graph[path] = []

        return graph
''',

"core/state/project_state.py": r'''
class ProjectState:

    def __init__(self):

        self.state = {

            "current_project": None,

            "files": [],

            "errors": [],

            "tasks": []
        }

    def update(
        self,
        key,
        value
    ):

        self.state[key] = value

    def get_state(self):

        return self.state
''',

"core/permissions/action_permissions.py": r'''
class ActionPermissions:

    def __init__(self):

        self.permissions = {

            "write_file": True,

            "delete_file": False,

            "run_terminal": True,

            "build_project": True
        }

    def allowed(
        self,
        action
    ):

        return self.permissions.get(
            action,
            False
        )
''',

"core/runtime/task_queue.py": r'''
class TaskQueue:

    def __init__(self):

        self.tasks = []

    def add_task(
        self,
        task
    ):

        self.tasks.append(task)

    def next_task(self):

        if self.tasks:

            return self.tasks.pop(0)

        return None
''',

"core/agents/roles.py": r'''
AGENT_ROLES = {

    "architect":
    "تصميم النظام",

    "planner":
    "تخطيط المشروع",

    "coder":
    "كتابة الكود",

    "reviewer":
    "مراجعة الكود",

    "debugger":
    "إصلاح المشاكل",

    "builder":
    "بناء المشروع",

    "researcher":
    "البحث"
}
''',

"core/context/context_builder.py": r'''
class ContextBuilder:

    def build(
        self,
        user_input,
        memory,
        workspace
    ):

        return f"""
        User Request:
        {user_input}

        Memory:
        {memory}

        Workspace:
        {workspace}
        """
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


print("\\n🔥 Universal Runtime Layers Ready")