#!/bin/env python

import sys
import os
from pathlib import Path

# fix python path stuff
if not __package__:
    pkg_src = os.path.dirname(os.path.dirname(__file__))
    sys.path.insert(0, pkg_src)

import health_club_system.member_functions as member_functions
import health_club_system.admin_functions as admin_functions
import health_club_system.trainer_functions as trainer_functions


import sqlalchemy as sa
DB_URL = "postgresql+psycopg://student:student@localhost:5432/healthapp"
engine = sa.create_engine(DB_URL)


def choice_menu(options: list[str]) -> str:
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
        return options[chosen_index + 1]


def handle_member() -> None:
    print("Member functions:")
    menu_choices = {
        "Create User": member_functions.create_user,
        "View Profile": member_functions.view_profile,
        "View Dashboard": member_functions.view_dashboard,
    }
    chosen = choice_menu(list(menu_choices.keys()))
    menu_choices[chosen]()


def handle_trainer() -> None:
    print("Trainer functions:")
    menu_choices = {}
    chosen = choice_menu(list(menu_choices.keys()))
    menu_choices[chosen]()


def handle_admin() -> None:
    print("Admin functions:")
    menu_choices = {}
    chosen = choice_menu(list(menu_choices.keys()))
    menu_choices[chosen]()


def setup_tables() -> None:
    sql_dir_path = Path(__file__).parent.parent / "sql"
    ddl_path = sql_dir_path / "DDL.sql"
    ddl_text = sa.text(ddl_path.read_text())
    with engine.begin() as conn:
        conn.execute(ddl_text)

def main() -> int:
    # with engine.begin() as conn:
    #     x = conn.execute(sa.text("SELECT current_database(), current_user;")).all()
    #     print(x)
    # return 0
    args = sys.argv[1:]
    if len(args) == 0:
        print("Please run with argument: 'member', 'trainer', or 'admin'.")
        return 1

    match args[0]:
        case "member":
            handle_member()

        case "trainer":
            handle_trainer()

        case "admin":
            handle_admin()

        case _:
            print(f"Unrecognized user type: {args[0]}")
            return 1

    return 0


if __name__ == "__main__":
    rc = main()
    sys.exit(rc)
