import os


content = r'''
from core.cognition.auto_agent import AutoAgent

from core.cognition.builder import ProjectBuilder
from core.cognition.tester import AutoTester
from core.cognition.exporter import Exporter
from core.cognition.runner import CodeRunner

from core.parsers.code_parser import CodeParser

from core.validators.code_validator import CodeValidator

from core.tools.dependency_installer import DependencyInstaller

from core.tools.tool_router import ToolRouter

from core.prompts.coding_prompt import STRICT_CODING_PROMPT


class MasterAgent:

    def __init__(self):

        self.agent = AutoAgent()

        self.builder = ProjectBuilder()

        self.tester = AutoTester()

        self.exporter = Exporter()

        self.runner = CodeRunner()

        self.parser = CodeParser()

        self.validator = CodeValidator()

        self.installer = DependencyInstaller()

        self.router = ToolRouter()

    def execute(
        self,
        user_input
    ):

        print("\\n🔥 Peacock Autonomous Agent\\n")

        # =========================
        # Environment Detection
        # =========================

        env = self.router.detect_environment(
            user_input
        )

        print(f"\\n🧠 Environment: {env}")

        # =========================
        # Prompt
        # =========================

        final_prompt = f"""
        {STRICT_CODING_PROMPT}

        Environment:
        {env}

        User Request:
        {user_input}
        """

        # =========================
        # Generate
        # =========================

        raw_response = self.agent.brain.executor.execute(
            final_prompt
        )

        print("\\n🧠 Raw Response:\\n")
        print(raw_response)

        # =========================
        # Parse
        # =========================

        code = self.parser.extract_code(
            raw_response
        )

        print("\\n⚡ Parsed Code:\\n")
        print(code)

        # =========================
        # Validate
        # =========================

        validation = self.validator.validate_python(
            code
        )

        print("\\n🧪 Validation:")
        print(validation)

        if not validation["valid"]:

            print("\\n❌ Invalid Python Code")

            return

        # =========================
        # Save
        # =========================

        path = self.agent.files.save_code(
            "ultimate_app.py",
            code
        )

        print(f"\\n💾 Saved: {path}")

        # =========================
        # Run
        # =========================

        result = self.runner.run_python(path)

        print("\\n🚀 Execution Result:")
        print(result)

        # =========================
        # Auto Install
        # =========================

        if not result["success"]:

            install = self.installer.install_missing(
                result["stderr"]
            )

            if install:

                print("\\n📦 Dependency Installed")
                print(install)

                # إعادة التشغيل

                result = self.runner.run_python(
                    path
                )

                print("\\n🔁 Re-Run Result:")
                print(result)

        # =========================
        # Testing
        # =========================

        test_result = self.tester.analyze_output(
            result
        )

        print("\\n🧪 Test Result:")
        print(test_result)

        # =========================
        # Build
        # =========================

        print("\\n🏗️ Building...")

        build_result = self.builder.build_python(
            path
        )

        print("\\n📦 Build Result:")
        print(build_result)

        # =========================
        # Export
        # =========================

        exported = self.exporter.export_project(
            path,
            "final_app.py"
        )

        print(f"\\n📤 Exported: {exported}")

        print("\\n🔥 Agent Completed Successfully")
'''


with open(
    "core/cognition/master_agent.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Brain Connected")