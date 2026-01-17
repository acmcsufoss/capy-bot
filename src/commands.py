from dataclasses import dataclass, asdict


@dataclass
class Command:
    name: str
    description: str


# using asdict to make json serializable
test_command = asdict(Command(name="test", description="test command"))
