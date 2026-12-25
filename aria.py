
import datetime
import json
import os

class AriaAI:
    def __init__(self):
        self.name = "ARIA"
        self.version = "1.0"
        self.memory_file = "memory.json"
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def remember(self, text):
        self.memory.append({
            "content": text,
            "date": str(datetime.datetime.now())
        })
        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(self.memory, f, ensure_ascii=False, indent=4)

    def start(self):
        print("ARIA AI ONLINE")
        print("Version:", self.version)
        while True:
            command = input("You: ")
            if command.lower() == "exit":
                break
            self.remember(command)
            print("ARIA: Information saved.")

if __name__ == "__main__":
    AriaAI().start()
