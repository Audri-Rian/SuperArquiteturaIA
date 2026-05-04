from app.agents.automation_agent import AutomationAgent
from app.agents.code_agent import CodeAgent
from app.agents.infra_agent import InfraAgent
from app.agents.memory_agent import MemoryAgent
from app.agents.research_agent import ResearchAgent
from app.agents.voice_agent import VoiceAgent


AGENTS = {
    "automation_agent": AutomationAgent(),
    "code_agent": CodeAgent(),
    "infra_agent": InfraAgent(),
    "research_agent": ResearchAgent(),
    "voice_agent": VoiceAgent(),
    "memory_agent": MemoryAgent(),
}


def get_agent(name: str):
    return AGENTS[name]
