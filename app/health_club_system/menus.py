from typing import Any
from health_club_system.fmt import fmt_column_name, ensure_ending


def choice_menu(options: list[str], header: str = "") -> str:
    if header:
        print(ensure_ending(header, ":"))
    for i, option in enumerate(options):
        print(f"{i+1}) {option}")
    try:
        chosen_index = int(input("Enter number:\n>>> "))
    except ValueError:
        chosen_index = 0
    if chosen_index < 1 or chosen_index > len(options):
        print(f"Invalid index: {chosen_index}. Try again.\n")
        return choice_menu(options)
    else:
        # valid index
        return options[chosen_index - 1]


def gather_values(values: dict[str, type]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for value_name, value_type in values.items():
        while True:
            user_input = input(f"Enter '{fmt_column_name(value_name)}' ({value_type.__name__}): ").strip()
            try:
                value = value_type(user_input)
                out[value_name] = value
                break
            except ValueError:
                print(
                    f"Type of entered value doesn't match, expected {value_type.__name__} but couldn't convert"
                )
                continue

    return out
