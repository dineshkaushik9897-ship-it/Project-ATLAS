class BaseAgent:
    def __init__(self, name):
        self.name = name
        self.status = "ready"

    def run(self, task):
        return {
            "agent": self.name,
            "status": self.status,
            "task": task,
            "message": "Agent initialized successfully"
        }


if __name__ == "__main__":
    agent = BaseAgent("ATLAS Base Agent")
    result = agent.run("System initialization")
    print(result)