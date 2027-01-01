"""What is particular to Kumo."""

from collections.abc import Callable
from typing import Any

# Option: its default and the values that it can have
OPTIONS: dict[str, tuple[Any, tuple[str, ...]]] = {}

# The class of a form field, by `kind` in the template tags
WIDGETS = {
    "text": "kumo-input",
    "file": "kumo-input",
    "checkbox": "kumo-checkbox",
    "select": "kumo-select",
    "textarea": "kumo-textarea",
    "invalid": "kumo-input-invalid",
}


def stylesheet(option: Callable[[str], Any]) -> str:
    return "allauth_cloudflare_kumo/css/cloudflare-kumo.css"
