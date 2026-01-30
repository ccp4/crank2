from . import __version__, common, parse


def main():
    common.Info(f"CRANK2, version {__version__}")
    parse.parse().ParseAndRun()


if __name__ == "__main__":
    main()
