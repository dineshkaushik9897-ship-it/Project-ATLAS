import unittest

from agents.base_agent import BaseAgent
from agents.trend_research_agent import TrendResearchAgent
from agents.research_agent import ResearchAgent
from agents.video_creation_agent import VideoCreationAgent
from agents.website_builder_agent import WebsiteBuilderAgent
from agents.app_builder_agent import AppBuilderAgent
from agents.analytics_agent import AnalyticsAgent


class TestAtlasAgents(unittest.TestCase):

    def test_base_agent(self):
        agent = BaseAgent("Test Agent")
        self.assertEqual(agent.run("test")["status"], "ready")

    def test_trend_agent(self):
        agent = TrendResearchAgent()
        self.assertEqual(
            agent.research("AI")["topic"], "AI"
        )

    def test_research_agent(self):
        agent = ResearchAgent()
        self.assertEqual(
            agent.research("AI")["topic"], "AI"
        )

    def test_video_agent(self):
        agent = VideoCreationAgent()
        result = agent.create_video("AI", "Test script")
        self.assertEqual(result["topic"], "AI")

    def test_website_agent(self):
        agent = WebsiteBuilderAgent()
        result = agent.build_website("Test", "Website")
        self.assertEqual(result["project"], "Test")

    def test_app_agent(self):
        agent = AppBuilderAgent()
        result = agent.build_app("Test", "App")
        self.assertEqual(result["app_name"], "Test")

    def test_analytics_agent(self):
        agent = AnalyticsAgent()
        result = agent.analyze(1000, 5.5)
        self.assertEqual(result["views"], 1000)


if __name__ == "__main__":
    unittest.main()