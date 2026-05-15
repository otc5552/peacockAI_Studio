import os


files = {

"core/tool_reasoning/tool_registry.py": r'''
class ToolRegistry:

    def __init__(self):

        self.tools = {

            "python": "Execute Python Files",

            "android_builder": "Build Android Apps",

            "web_builder": "Build Websites",

            "pdf_engine": "Generate PDF",

            "word_engine": "Generate Word",

            "ppt_engine": "Generate PowerPoint",

            "terminal": "Execute Commands"
        }

    def get_tools(self):

        return self.tools
''',

"core/tool_reasoning/tool_selector.py": r'''
class ToolSelector:

    def select(
        self,
        user_input
    ):

        text = user_input.lower()

        tools = []

        if "apk" in text:

            tools.append(
                "android_builder"
            )

        if "موقع" in text:

            tools.append(
                "web_builder"
            )

        if "pdf" in text:

            tools.append(
                "pdf_engine"
            )

        if "بايثون" in text:

            tools.append(
                "python"
            )

        return tools
''',

"core/tool_reasoning/risk_analyzer.py": r'''
class RiskAnalyzer:

    def analyze(
        self,
        tools
    ):

        risks = []

        dangerous = [

            "terminal"
        ]

        for tool in tools:

            if tool in dangerous:

                risks.append(
                    f"Risky Tool: {tool}"
                )

        return risks
''',

"core/tool_reasoning/execution_planner.py": r'''
class ExecutionPlanner:

    def build_plan(
        self,
        tools
    ):

        steps = []

        for tool in tools:

            steps.append(

                f"Execute {tool}"
            )

        return steps
''',

"core/tool_reasoning/tool_reasoner.py": r'''
from core.tool_reasoning.tool_registry import ToolRegistry

from core.tool_reasoning.tool_selector import ToolSelector

from core.tool_reasoning.risk_analyzer import RiskAnalyzer

from core.tool_reasoning.execution_planner import ExecutionPlanner


class ToolReasoner:

    def __init__(self):

        self.registry = ToolRegistry()

        self.selector = ToolSelector()

        self.risk = RiskAnalyzer()

        self.planner = ExecutionPlanner()

    def reason(
        self,
        user_input
    ):

        print("\\n🧠 Tool Reasoning\\n")

        tools = self.selector.select(
            user_input
        )

        print("\\n🛠️ Selected Tools:")

        print(tools)

        risks = self.risk.analyze(
            tools
        )

        print("\\n⚠️ Risks:")

        print(risks)

        plan = self.planner.build_plan(
            tools
        )

        print("\\n📋 Execution Plan:")

        print(plan)

        return {

            "tools": tools,

            "risks": risks,

            "plan": plan
        }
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


print("\\n🔥 Autonomous Tool Reasoning Ready")