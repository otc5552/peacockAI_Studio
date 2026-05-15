import os


files = {

"core/project/project_generator.py": r'''
import os

from core.models.qwen_modes import QwenModes

from core.validators.code_validator import CodeValidator


class ProjectGenerator:

    def __init__(self):

        self.brain = QwenModes()

        self.validator = CodeValidator()

    def generate_project(
        self,
        project_name,
        files
    ):

        project_path = f"workspace/{project_name}"

        os.makedirs(
            project_path,
            exist_ok=True
        )

        generated_files = []

        for file in files:

            print(f"\\n🧠 Generating: {file}")

            prompt = f"""
            Generate complete code for:

            {file}

            The project is:
            {project_name}

            Return code only.
            """

            code = self.brain.ask(
                "coder",
                prompt
            )

            validation = self.validator.validate_python(
                code
            )

            if validation["valid"]:

                full_path = f"{project_path}/{file}"

                with open(
                    full_path,
                    "w",
                    encoding="utf-8"
                ) as f:

                    f.write(code)

                generated_files.append(
                    full_path
                )

                print(f"✅ Saved: {full_path}")

            else:

                print(f"❌ Invalid: {file}")
                print(validation)

        return generated_files
''',

"core/project/project_planner.py": r'''
from core.models.qwen_modes import QwenModes


class ProjectPlanner:

    def __init__(self):

        self.brain = QwenModes()

    def create_plan(
        self,
        user_input
    ):

        prompt = f"""
        Analyze this software project.

        User Request:
        {user_input}

        Return only file names.

        Example:
        main.py
        ui.py
        api.py
        """

        response = self.brain.ask(
            "planner",
            prompt
        )

        lines = response.splitlines()

        files = []

        for line in lines:

            line = line.strip()

            if ".py" in line:

                files.append(
                    line.replace("-", "").strip()
                )

        return files
''',

"core/project/project_manager.py": r'''
from core.project.project_planner import ProjectPlanner

from core.project.project_generator import ProjectGenerator


class ProjectManager:

    def __init__(self):

        self.planner = ProjectPlanner()

        self.generator = ProjectGenerator()

    def build_project(
        self,
        user_input
    ):

        print("\\n🧠 Planning Project...")

        files = self.planner.create_plan(
            user_input
        )

        print("\\n📁 Files:")

        for file in files:

            print(file)

        generated = self.generator.generate_project(

            "generated_project",

            files
        )

        print("\\n🔥 Project Generated")

        return generated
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


print("\\n🔥 Project Engine Ready")