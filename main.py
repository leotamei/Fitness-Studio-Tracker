from storage.json_storage import JsonStorage
from cli.cli_handler import CLIHandler


def main():
    storage = JsonStorage("data/gym_data.json")
    studio = storage.load()
    cli = CLIHandler(studio, storage)
    cli.run()


if __name__ == "__main__":
    main()