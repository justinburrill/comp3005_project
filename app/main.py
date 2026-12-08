#!/bin/env python

import sys

def handle_member():
    print("member functions...")

def handle_trainer():
    print("trainer functions...")

def handle_admin():
    print("admin functions...")

def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("Please run with argument: 'member', 'trainer', or 'admin'.")
        sys.exit(1)

    match args[0]:
        case 'member':
            handle_member()

        case 'trainer':
            handle_trainer()

        case 'admin':
            handle_admin()

        case _:
            print(f"Unrecognized user type: {args[0]}")
            sys.exit(1)


if __name__ == "__main__":
    main()
