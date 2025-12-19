import os
import json

from ttraft.state_machine import StateMachine


class JsonStateMachine(StateMachine):
    def __init__(self, persistent_dir):
        self.file = os.path.join(persistent_dir, "state_machine.json")
        self.data = {}
        self.load()

    def apply_command(self, command):
        self.data.update(command)
        with open(self.file, "w") as f:
            json.dump(self.data, f, indent=2)

    def apply_snapshot(self, snapshot):
        self.data = snapshot
        with open(self.file, "w") as f:
            json.dump(self.data, f, indent=2)

    def get_snapshot(self):
        return self.data
        
    def load(self):
        try:
            with open(self.file) as f:
                self.data = json.load(f)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            self.data = {}
