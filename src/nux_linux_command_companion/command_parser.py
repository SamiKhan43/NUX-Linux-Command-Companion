import shlex

def parse_command(command_text: str, wrapper_names: set[str]):
    parts = shlex.split(command_text)

    if not parts:
        return None

    wrappers = []

    while parts and parts[0] in wrapper_names:
        wrappers.append(parts.pop(0))

    if not parts:
        return None

    return {
        "wrappers": wrappers,
        "command": parts[0],
        "arguments": parts[1:],
    }

    