#!/bin/env python

import sys
import os
from pathlib import Path

# fix python path stuff
if not __package__:
    pkg_src = os.path.dirname(os.path.dirname(__file__))
    sys.path.insert(0, pkg_src)

from health_club_system.menus import choice_menu
import health_club_system.member_functions as member_functions
import health_club_system.admin_functions as admin_functions
import health_club_system.trainer_functions as trainer_functions
import health_club_system.db as db

import sqlalchemy as sa


def handle_member() -> None:
    print("Member functions:")
    menu_choices = {
        "Create User": member_functions.create_user,
        "View Profile": member_functions.view_profile,
        "View Dashboard": member_functions.view_dashboard,
    }
    chosen = choice_menu(list(menu_choices.keys()))
    func = menu_choices[chosen]
    func()


def handle_trainer() -> None:
    print("Trainer functions:")
    menu_choices = {
        "Set Availability": trainer_functions.set_availability,
        "View Schedule": trainer_functions.view_schedule,
        "Member Lookup": trainer_functions.member_lookup
    }
    chosen = choice_menu(list(menu_choices.keys()))
    menu_choices[chosen]()


def handle_admin() -> None:
    print("Admin functions:")
    menu_choices = {}
    chosen = choice_menu(list(menu_choices.keys()))
    menu_choices[chosen]()


def setup_tables() -> None:
    sql_dir_path = Path(__file__).parent.parent.parent / "sql"
    if not sql_dir_path.exists():
        print(f"Path doesn't exist: {sql_dir_path}")
        sys.exit(1)
    ddl_path = sql_dir_path / "DDL.sql"
    ddl_text = sa.text(ddl_path.read_text())
    dml_path = sql_dir_path / "DML.sql"
    dml_text = sa.text(dml_path.read_text())
    with db.engine.begin() as conn:
        conn.execute(ddl_text)
        conn.execute(dml_text)


def main() -> int:
    args = sys.argv[1:]

    setup_tables()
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
