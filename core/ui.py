from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

console = Console()


def show(question: str, answer: str, agent: str) -> None:
    console.print()
    console.print(Panel(question, title="Вопрос", border_style="cyan", padding=(0, 2)))
    text = answer.strip() or "Модель вернула пустой ответ."
    console.print(
        Panel(
            Markdown(text),
            title=f"Ответ · {agent}",
            border_style="green",
            padding=(1, 2),
        )
    )
    console.print()