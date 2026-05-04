# parser.py - For Fuzzing Exercise

def vulnerable_parser(input_string):
    """Vulnerable parser function (used in fuzzing lab)"""
    if input_string.startswith("SAFE:"):
        command = input_string[5:]
        parts = command.split('|')
        if len(parts) == 2:
            # Vulnerable command simulation
            return f"Executing {parts[0]} with arg {parts[1]}"
    return "Invalid command"


def safe_parser(input_string: str) -> str:
    """Secure version with input validation"""
    if not isinstance(input_string, str) or len(input_string) > 256:
        return "Invalid input"
    
    if not input_string.startswith("SAFE:"):
        return "Invalid command"
    
    command = input_string[5:]
    parts = command.split('|')
    
    if len(parts) != 2 or not all(parts):
        return "Invalid command"
    
    cmd, arg = parts
    allowed_commands = {"print", "echo", "log"}
    
    if cmd not in allowed_commands:
        return "Command not allowed"
    
    if not arg.isalnum():
        return "Invalid argument"
    
    return f"Safely executing {cmd} with arg {arg}"


if __name__ == "__main__":
    print("Parser functions loaded.")