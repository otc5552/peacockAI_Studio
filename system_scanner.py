import os
import ast
import importlib


ROOT = "core"


missing_imports = []

syntax_errors = []

python_files = []


# =========================
# جمع الملفات
# =========================

for root, dirs, files in os.walk(ROOT):

    for file in files:

        if file.endswith(".py"):

            full = os.path.join(
                root,
                file
            )

            python_files.append(full)


print(f"\n🔥 Total Python Files: {len(python_files)}\n")


# =========================
# فحص Syntax
# =========================

for path in python_files:

    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            code = f.read()

        ast.parse(code)

        print(f"✅ Syntax OK: {path}")

    except Exception as e:

        syntax_errors.append(
            (path, str(e))
        )

        print(f"❌ Syntax Error: {path}")

        print(e)


# =========================
# فحص Imports
# =========================

print("\n🔥 Checking Imports...\n")


for path in python_files:

    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            code = f.read()

        tree = ast.parse(code)

        for node in ast.walk(tree):

            if isinstance(node, ast.Import):

                for name in node.names:

                    module = name.name

                    try:

                        importlib.import_module(
                            module
                        )

                    except Exception as e:

                        missing_imports.append(
                            (
                                path,
                                module,
                                str(e)
                            )
                        )

                        print(

                            f"❌ Missing Import:\n"
                            f"File: {path}\n"
                            f"Module: {module}\n"
                        )

            elif isinstance(node, ast.ImportFrom):

                module = node.module

                if module:

                    try:

                        importlib.import_module(
                            module
                        )

                    except Exception as e:

                        missing_imports.append(
                            (
                                path,
                                module,
                                str(e)
                            )
                        )

                        print(

                            f"❌ Missing Import:\n"
                            f"File: {path}\n"
                            f"Module: {module}\n"
                        )

    except:
        pass


# =========================
# النتائج
# =========================

print("\n========================")
print("🔥 FINAL REPORT")
print("========================\n")


print(
    f"✅ Python Files: {len(python_files)}"
)

print(
    f"❌ Syntax Errors: {len(syntax_errors)}"
)

print(
    f"❌ Missing Imports: {len(missing_imports)}"
)


if syntax_errors:

    print("\n🔥 Syntax Errors:\n")

    for err in syntax_errors:

        print(err)


if missing_imports:

    print("\n🔥 Missing Imports:\n")

    for err in missing_imports:

        print(err)