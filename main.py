"""Main entry point for AI Agent"""
from cli import CLIRunner


def main():
    """Main function to start the AI Agent CLI"""
    try:
        cli = CLIRunner()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋")
    except Exception as e:
        print(f"\nError: {e}")
        exit(1)


if __name__ == "__main__":
    main()