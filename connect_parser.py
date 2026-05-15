import os


content = r'''
from core.cognition.auto_agent import AutoAgent

from core.cognition.builder import ProjectBuilder
from core.cognition.tester import AutoTester
from core.cognition.exporter import Exporter
from core.cognition.runner import CodeRunner

from core.parsers.code_parser import CodeParser


class MasterAgent:

    def __init__(self):

        self.agent = AutoAgent()

        self.builder = ProjectBuilder()

        self.tester = AutoTester()

        self.exporter = Exporter()

        self.runner = CodeRunner()

        self.parser = CodeParser()

    def execute(
        self,
        user_input
    ):

        print("\\n🔥 بدء تشغيل الوكيل الذكي\\n")

        # =========================
        # توليد
        # =========================

        raw_response = self.agent.brain.executor.execute(
            user_input
        )

        print("\\n🧠 Raw Response:\\n")
        print(raw_response)

        # =========================
        # استخراج الكود
        # =========================

        response = self.parser.extract_code(
            raw_response
        )

        print("\\n⚡ Clean Code:\\n")
        print(response)

        # =========================
        # حفظ
        # =========================

        path = self.agent.files.save_code(
            "ultimate_app.py",
            response
        )

        print(f"\\n💾 Saved: {path}")

        # =========================
        # تشغيل
        # =========================

        result = self.runner.run_python(path)

        print("\\n🚀 Execution Result:")
        print(result)

        # =========================
        # اختبار
        # =========================

        test_result = self.tester.analyze_output(
            result
        )

        print("\\n🧪 Test Result:")
        print(test_result)

        # =========================
        # إصلاح تلقائي
        # =========================

        if test_result["status"] == "failed":

            print("\\n🛠️ محاولة الإصلاح...")

            fixed_raw = self.agent.corrector.fix_code(
                response,
                result["stderr"]
            )

            fixed_code = self.parser.extract_code(
                fixed_raw
            )

            fixed_path = self.agent.files.save_code(
                "ultimate_app_fixed.py",
                fixed_code
            )

            print(f"\\n✅ Fixed File: {fixed_path}")

            path = fixed_path

        # =========================
        # Build
        # =========================

        print("\\n🏗️ Building EXE...")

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

        print("\\n🔥 المهمة انتهت بنجاح")
'''


with open(
    "core/cognition/master_agent.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Parser Connected Successfully")