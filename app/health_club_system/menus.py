from typing import Any, Mapping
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


def gather_values(values: Mapping[str, type | list[str]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for value_name, value_type in values.items():
        value_type_text = ""
        if type(value_type) is list:
            value_type_text = ", ".join(value_type)
        elif type(value_type) is type:
            value_type_text = value_type.__name__
        while True:
            user_input = input(f"Enter '{fmt_column_name(value_name)}' ({value_type_text}): ").strip()
            try:
                value = user_input
                if type(value_type) is list:
                    if user_input not in value_type:
                        raise ValueError(f"String '{user_input}' not in {value_type}")
                elif type(value_type) is type:
                    value = value_type(user_input)
                out[value_name] = value
                break
            except ValueError:
                print(
                    f"Type of entered value doesn't match, expected {value_type_text} but couldn't convert"
                )
                continue

    return out
