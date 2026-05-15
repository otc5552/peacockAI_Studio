import os


content = r'''
from core.cognition.auto_agent import AutoAgent

from core.cognition.builder import ProjectBuilder
from core.cognition.tester import AutoTester
from core.cognition.exporter import Exporter
from core.cognition.runner import CodeRunner


class MasterAgent:

    def __init__(self):

        self.agent = AutoAgent()

        self.builder = ProjectBuilder()

        self.tester = AutoTester()

        self.exporter = Exporter()

        self.runner = CodeRunner()

    def execute(
        self,
        user_input
    ):

        print("\n🔥 بدء تشغيل الوكيل الذكي\n")

        # =========================
        # توليد الكود
        # =========================

        response = self.agent.brain.executor.execute(
            user_input
        )

        print("\n🧠 Generated Code:\n")
        print(response)

        # =========================
        # حفظ الملف
        # =========================

        path = self.agent.files.save_code(
            "ultimate_app.py",
            response
        )

        print(f"\n💾 Saved: {path}")

        # =========================
        # تشغيل البرنامج
        # =========================

        result = self.runner.run_python(path)

        print("\n🚀 Execution Result:")
        print(result)

        # =========================
        # اختبار
        # =========================

        test_result = self.tester.analyze_output(
            result
        )

        print("\n🧪 Test Result:")
        print(test_result)

        # =========================
        # تصليح تلقائي
        # =========================

        if test_result["status"] == "failed":

            print("\n🛠️ محاولة الإصلاح...")

            fixed_code = self.agent.corrector.fix_code(
                response,
                result["stderr"]
            )

            fixed_path = self.agent.files.save_code(
                "ultimate_app_fixed.py",
                fixed_code
            )

            print(f"\n✅ Fixed File: {fixed_path}")

            path = fixed_path

        # =========================
        # Build EXE
        # =========================

        print("\n🏗️ Building EXE...")

        build_result = self.builder.build_python(
            path
        )

        print("\n📦 Build Result:")
        print(build_result)

        # =========================
        # Export
        # =========================

        exported = self.exporter.export_project(
            path,
            "final_app.py"
        )

        print(f"\n📤 Exported: {exported}")

        print("\n🔥 المهمة انتهت بنجاح")
'''


os.makedirs(
    "core/cognition",
    exist_ok=True
)

with open(
    "core/cognition/master_agent.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Master Agent Built")