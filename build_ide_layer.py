import os


files = {

"core/ide/file_intelligence.py": r'''
import os
import ast


class FileIntelligence:

    def analyze_file(
        self,
        path
    ):

        try:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

            tree = ast.parse(content)

            imports = []

            functions = []

            classes = []

            for node in ast.walk(tree):

                if isinstance(node, ast.Import):

                    for n in node.names:

                        imports.append(n.name)

                elif isinstance(node, ast.ImportFrom):

                    imports.append(node.module)

                elif isinstance(node, ast.FunctionDef):

                    functions.append(node.name)

                elif isinstance(node, ast.ClassDef):

                    classes.append(node.name)

            return {

                "path": path,

                "imports": imports,

                "functions": functions,

                "classes": classes
            }

        except Exception as e:

            return {

                "path": path,

                "error": str(e)
            }
''',

"core/ide/workspace_indexer.py": r'''
import os

from core.ide.file_intelligence import FileIntelligence


class WorkspaceIndexer:

    def __init__(self):

        self.analyzer = FileIntelligence()

    def index(
        self,
        workspace="workspace"
    ):

        results = []

        for root, dirs, files in os.walk(workspace):

            for file in files:

                if file.endswith(".py"):

                    full = os.path.join(
                        root,
                        file
                    )

                    results.append(

                        self.analyzer.analyze_file(
                            full
                        )
                    )

        return results
''',

"core/ide/file_editor.py": r'''
class FileEditor:

    def replace_text(
        self,
        path,
        old,
        new
    ):

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            content = f.read()

        content = content.replace(
            old,
            new
        )

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(content)

        return True
''',

"core/ide/diff_manager.py": r'''
import difflib


class DiffManager:

    def compare(
        self,
        old_text,
        new_text
    ):

        diff = difflib.unified_diff(

            old_text.splitlines(),

            new_text.splitlines(),

            lineterm=""
        )

        return "\\n".join(diff)
''',

"core/ide/vscode_bridge.py": r'''
import subprocess


class VSCodeBridge:

    def open_project(
        self,
        path
    ):

        subprocess.Popen(

            f'code "{path}"',

            shell=True
        )

        return {
            "success": True
        }
''',

"core/ide/import_mapper.py": r'''
class ImportMapper:

    def map_imports(
        self,
        indexed_files
    ):

        mapping = {}

        for item in indexed_files:

            mapping[
                item["path"]
            ] = item.get(
                "imports",
                []
            )

        return mapping
''',

"core/ide/project_understanding.py": r'''
class ProjectUnderstanding:

    def summarize(
        self,
        indexed_files
    ):

        total_files = len(indexed_files)

        total_functions = 0

        total_classes = 0

        for item in indexed_files:

            total_functions += len(
                item.get(
                    "functions",
                    []
                )
            )

            total_classes += len(
                item.get(
                    "classes",
                    []
                )
            )

        return {

            "files":
            total_files,

            "functions":
            total_functions,

            "classes":
            total_classes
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


print("\\n🔥 IDE Intelligence Layer Ready")