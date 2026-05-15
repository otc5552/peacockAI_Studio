import os


content = r'''
import re


class CodeParser:

    def extract_code(
        self,
        text
    ):

        # =========================
        # Markdown Blocks
        # =========================

        matches = re.findall(

            r"```(?:python)?(.*?)```",

            text,

            re.DOTALL
        )

        if matches:

            return matches[0].strip()

        # =========================
        # محاولة استخراج import
        # =========================

        lines = text.splitlines()

        code_lines = []

        started = False

        for line in lines:

            if (
                "import " in line
                or "from " in line
                or "class " in line
                or "def " in line
            ):

                started = True

            if started:

                code_lines.append(line)

        if code_lines:

            return "\\n".join(code_lines)

        return text.strip()
'''


os.makedirs(
    "core/parsers",
    exist_ok=True
)

with open(
    "core/parsers/code_parser.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Code Parser Created")