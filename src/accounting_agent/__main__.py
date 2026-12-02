"""Command-line entry point for the accounting agent."""

import argparse

from accounting_agent.agents.classifier import classify_expense


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify an accounting expense.")
    parser.add_argument("description", help="Expense description to classify.")
    args = parser.parse_args()
    print(classify_expense(args.description))


if __name__ == "__main__":
    main()
