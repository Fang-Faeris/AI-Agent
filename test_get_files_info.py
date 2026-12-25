from textwrap import indent

from functions.get_files_info import get_files_info


def main() -> None:
    """Print valid directory listings and outside-path errors."""
    print("Result for current directory:")
    print(indent(get_files_info("calculator", "."), "  "))

    print("Result for 'pkg' directory:")
    print(indent(get_files_info("calculator", "pkg"), "  "))

    print("Result for '/bin' directory:")
    print(indent(get_files_info("calculator", "/bin"), "    "))

    print("Result for '../' directory:")
    print(indent(get_files_info("calculator", "../"), "    "))


if __name__ == "__main__":
    main()
