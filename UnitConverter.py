import sys


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] in ("--gui", "-g"):
        from boundary.gui import main as gui_main

        raise SystemExit(gui_main())

    from boundary.cli import main as cli_main

    cli_main()


if __name__ == "__main__":
    main()
