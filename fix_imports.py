files_to_fix = {

    "core/ai/__init__.py": [

        ("import code_analyzer",
         "from . import code_analyzer"),

        ("import code_generator",
         "from . import code_generator"),

        ("import code_fixer",
         "from . import code_fixer"),

        ("import code_explainer",
         "from . import code_explainer"),

        ("import code_refactorer",
         "from . import code_refactorer"),

        ("import context_manager",
         "from . import context_manager"),

        ("import conversation_manager",
         "from . import conversation_manager"),

        ("import suggestion_engine",
         "from . import suggestion_engine"),

        ("import testing_framework",
         "from . import testing_framework"),

        ("import performance_analyzer",
         "from . import performance_analyzer")
    ],

    "core/workspace/summarizer.py": [

        ("import scanner",
         "from core.workspace import scanner")
    ]
}


for path, replacements in files_to_fix.items():

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        content = f.read()

    for old, new in replacements:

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

    print(f"✅ Fixed: {path}")


print("\n🔥 Imports Fixed")