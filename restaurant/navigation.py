from enum import Enum


class Destination(str, Enum):
    MENU = "menu"
    CATEGORY = "category"
    ORDER = "order"


def visible_marker(destination: Destination, selected_marker: str | None) -> str | None:
    if destination == Destination.MENU:
        return None
    return selected_marker


def should_load_subcategories(destination: Destination) -> bool:
    return destination == Destination.CATEGORY
