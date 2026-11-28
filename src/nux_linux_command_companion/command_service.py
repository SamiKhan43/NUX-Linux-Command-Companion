from nux_linux_command_companion.data_loader import load_commands
import shlex

def find_command(name: str):
    commands = load_commands()

    for command in commands:
        if command["name"] == name:
            return command

    return None

def get_command_dna(command_text: str):
    parts = shlex.split(command_text)

    if not parts:
        return None

    command_name = parts[0]

    if command_name == "sudo":
        if len(parts) < 2:
            return None

        command_name = parts[1]

    command = find_command(command_name)

    if command is None:
        return None

    return command.get("dna", [])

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

def get_categories():
    commands = load_commands()
    categories = set()

    for command in commands:
        categories.add(command["category"])

    return sorted(categories)
