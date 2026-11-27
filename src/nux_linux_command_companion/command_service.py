from nux_linux_command_companion.data_loader import load_commands


def find_command(name: str):
    commands = load_commands()

    for command in commands:
        if command["name"] == name:
            return command

    return None

def search_command(keyword: str):
    commands = load_commands()
    results = []

    keyword = keyword.lower()

    for command in commands:
        if (
            keyword in command["name"].lower()
            or keyword in command["category"].lower()
            or keyword in command["description"].lower()
        ):
            results.append(command)

    return results

def explore_commands(category: str):
    commands = load_commands()
    result = []

    category = category.lower()

    for command in commands:
        if command["category"].lower() == category:
            result.append(command)

    return result
