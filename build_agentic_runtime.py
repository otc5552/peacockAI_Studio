import os


files = {

"core/agentic/reflection_engine.py": r'''
class ReflectionEngine:

    def reflect(
        self,
        user_goal,
        generated_code,
        execution_result
    ):

        problems = []

        if "error" in str(execution_result).lower():

            problems.append(
                "Runtime Error"
            )

        if len(generated_code) < 50:

            problems.append(
                "Code Too Small"
            )

        return {
            "success": len(problems) == 0,
            "problems": problems
        }
''',

"core/agentic/retry_engine.py": r'''
class RetryEngine:

    def should_retry(
        self,
        reflection
    ):

        return not reflection["success"]
''',

"core/agentic/memory_engine.py": r'''
class MemoryEngine:

    def __init__(self):

        self.memory = []

    def remember(
        self,
        item
    ):

        self.memory.append(item)

    def recall(self):

        return self.memory
''',

"core/agentic/workspace_brain.py": r'''
import os


class WorkspaceBrain:

    def scan(
        self,
        path="workspace"
    ):

        results = []

        for root, dirs, files in os.walk(path):

            for file in files:

                results.append(
                    os.path.join(root, file)
                )

        return results
''',

"core/agentic/tool_planner.py": r'''
class ToolPlanner:

    def select_tools(
        self,
        user_input
    ):

        text = user_input.lower()

        tools = []

        if "pdf" in text:

            tools.append("pdf_tool")

        if "word" in text:

            tools.append("word_tool")

        if "powerpoint" in text:

            tools.append("ppt_tool")

        if "android" in text:

            tools.append("android_builder")

        if "website" in text:

            tools.append("web_builder")

        if not tools:

            tools.append("python_builder")

        return tools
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


print("\\n🔥 Agentic Runtime Ready")