from core.models.qwen_modes import QwenModes


brain = QwenModes()


print(

    brain.ask(

        "planner",

        "اعمل لعبة ثعبان ببايثون"

    )
)