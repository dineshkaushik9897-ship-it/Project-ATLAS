from agents.base_agent import BaseAgent


class VideoCreationAgent(BaseAgent):

    def __init__(self):
        super().__init__("Video Creation Agent")

    def create_video(self, topic, script):
        return {
            "agent": self.name,
            "topic": topic,
            "script": script,
            "status": "creation_pending",
            "message": "Video creation module initialized"
        }


if __name__ == "__main__":
    agent = VideoCreationAgent()

    result = agent.create_video(
        "Artificial Intelligence",
        "A short video about AI technology."
    )

    print(result)