from dataclasses import dataclass

@dataclass
class Command:
    name: str
    description: str

test_command = Command(
    name="test",
    description="test command"
)
