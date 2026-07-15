"""
FIP CLI Utilities - Custom Styled Console and Themes.
"""
from rich.console import Console
from rich.theme import Theme

FIP_THEME = Theme({
    "info": "cyan",
    "success": "green bold",
    "warning": "yellow bold",
    "error": "red bold",
    "header": "magenta bold",
    "accent": "deep_pink3 bold",
    "fip_banner": "bold gold3",
})

console = Console(theme=FIP_THEME)
