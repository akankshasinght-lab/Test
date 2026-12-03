"""Small sample for the Flowdesk Git test."""


def greet(name: str) -> str:
    clean_name = name.strip()
    return f"Hello, {clean_name or 'world'}!"
