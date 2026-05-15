import os


content = r'''
from core.kernel.runtime_kernel import RuntimeKernel

from core.ide.workspace_indexer import WorkspaceIndexer

from core.ide.project_understanding import ProjectUnderstanding

from core.ide.import_mapper import ImportMapper

from core.context.context_orchestrator import ContextOrchestrator

from core.actions.action_loop import ActionLoop

from core.runtime.live_preview import LivePreview

from core.web.react_builder import ReactBuilder

from core.web.npm_runtime import NPMRuntime

from core.android.gradle_builder import GradleBuilder

from core.android.apk_exporter import APKExporter


class FullRuntime:

    def __init__(self):

        self.kernel = RuntimeKernel()

        self.indexer = WorkspaceIndexer()

        self.understanding = ProjectUnderstanding()

        self.import_mapper = ImportMapper()

        self.context = ContextOrchestrator()

        self.action_loop = ActionLoop()

        self.preview = LivePreview()

        self.react = ReactBuilder()

        self.npm = NPMRuntime()

        self.gradle = GradleBuilder()

        self.apk = APKExporter()

    def run(
        self,
        user_input
    ):

        print("\\n🔥 FULL PEACOCK RUNTIME\\n")

        # =========================
        # Runtime Kernel
        # =========================

        self.kernel.think(
            user_input
        )

        # =========================
        # Workspace Index
        # =========================

        indexed = self.indexer.index()

        print("\\n📁 Indexed Files:")

        print(indexed)

        # =========================
        # Project Understanding
        # =========================

        understanding = self.understanding.summarize(
            indexed
        )

        print("\\n🧠 Project Understanding:")

        print(understanding)

        # =========================
        # Import Mapping
        # =========================

        imports = self.import_mapper.map_imports(
            indexed
        )

        print("\\n🔗 Imports:")

        print(imports)

        # =========================
        # Long Context
        # =========================

        context = self.context.build_context(

            user_input,

            indexed
        )

        print("\\n🧠 Long Context:")

        print(context)

        # =========================
        # Action Loop
        # =========================

        runtime_state = {

            "files":
            indexed,

            "errors":
            []
        }

        self.action_loop.run(
            runtime_state
        )

        # =========================
        # React Example
        # =========================

        if "react" in user_input.lower():

            result = self.react.create_project(
                "peacock_web"
            )

            print("\\n🌐 React Result:")

            print(result)

            self.npm.install(
                "peacock_web"
            )

            self.npm.run_dev(
                "peacock_web"
            )

            self.preview.open()

        # =========================
        # Android Example
        # =========================

        if "android" in user_input.lower():

            build = self.gradle.build(
                "android_project"
            )

            print("\\n📱 Android Build:")

            print(build)

            apk = self.apk.find_apk(
                "android_project"
            )

            print("\\n📦 APK:")

            print(apk)

        print("\\n🔥 FULL RUNTIME COMPLETE")
'''


with open(
    "full_runtime.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ Full Runtime Built")