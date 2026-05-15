import os


files = {

"core/critics/critic_agent.py": r'''
class CriticAgent:

    def critique(
        self,
        code
    ):

        feedback = []

        if "eval(" in code:

            feedback.append(
                "Avoid eval() for security"
            )

        if len(code) < 50:

            feedback.append(
                "Code too small"
            )

        if "except:" in code:

            feedback.append(
                "Use specific exceptions"
            )

        return feedback
''',

"core/critics/improvement_agent.py": r'''
class ImprovementAgent:

    def improve(
        self,
        code,
        feedback
    ):

        improved = code

        for item in feedback:

            if "eval" in item:

                improved = improved.replace(

                    "eval(",

                    "# safer_eval("
                )

        return improved
''',

"core/critics/self_improving_loop.py": r'''
from core.critics.critic_agent import CriticAgent

from core.critics.improvement_agent import ImprovementAgent


class SelfImprovingLoop:

    def __init__(self):

        self.critic = CriticAgent()

        self.improver = ImprovementAgent()

    def run(
        self,
        code
    ):

        print("\\n🪞 Starting Self Critique Loop\\n")

        for i in range(3):

            print(f"\\n🔁 Iteration: {i+1}")

            feedback = self.critic.critique(
                code
            )

            print("\\n📋 Feedback:")

            print(feedback)

            if not feedback:

                print("\\n✅ Code Approved")

                break

            code = self.improver.improve(

                code,

                feedback
            )

        return code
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


print("\\n🔥 Self Improving Runtime Ready")