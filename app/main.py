import sys


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("Please run with argument: 'member', 'trainer', or 'admin'.")
        sys.exit(1)
    match args[0]:
        case 'member':
            pass
        case 'trainer':
            pass
        case 'admin':
            pass
        case _:
            print(f"Unrecognized user type: {args[0]}")
            sys.exit(1)


if __name__ == "__main__":
    main()
