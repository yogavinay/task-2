from __future__ import annotations

from rich.console import Console
from rich.text import Text

console = Console()


def print_banner() -> None:
    banner = r"""
 _      _   _  ____    _    
| |    | | | |/ ___|  / \   
| |    | | | | |     / _ \  
| |___ | |_| | |___ / ___ \ 
|_____| \___/ \____/_/   \_\
"""
    console.print(Text(banner, style="bold green"))
    console.print(Text("LUCA | 10X Technologies", style="bold green"))
    console.print()


def print_user(text: str) -> None:
    console.print(Text("You: ", style="bold cyan") + Text(text, style="cyan"))


def print_luca(text: str) -> None:
    console.print(Text("LUCA: ", style="bold green") + Text(text, style="green"))


def print_status(text: str) -> None:
    console.print(Text(text, style="dim italic"))


def print_error(text: str) -> None:
    console.print(Text(text, style="bold red"))

