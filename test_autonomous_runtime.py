from full_runtime import FullRuntime

from core.autonomous.autonomous_loop import AutonomousLoop


runtime = FullRuntime()

loop = AutonomousLoop()


history = loop.run(

    runtime,

    "اعمل آلة حاسبة ببايثون"
)


print(history)