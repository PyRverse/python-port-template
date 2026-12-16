"""Run with python examples/input_contract.py after installing the package."""

from pyrverse_port import center


def main() -> None:
    """Demonstrate three cases in the documented input contract."""
    print(f"Iterator: {center(iter((1.0, 2.0, 6.0)))}")
    print(f"Constant: {center((7.0, 7.0, 7.0))}")

    try:
        center(())
    except ValueError:
        print("Empty: ValueError (there is no arithmetic mean).")


if __name__ == "__main__":
    main()
