from typing import Dict, Any
from agents.base_agent import ConversationalAgent


class LinkedAgent(ConversationalAgent):
    """Separater Agent, der in Tonalität/Begriffen an den Eltern-Agenten anknüpft."""

    def __init__(
        self,
        agent_id: str,
        display_name: str,
        parent_agent: ConversationalAgent,
        topic_profile: Dict[str, Any],
    ) -> None:
        self.parent_agent = parent_agent
        self.topic_profile = topic_profile or {}
        system_instructions = self._compose_system(parent_agent, topic_profile)
        super().__init__(
            agent_id=agent_id,
            display_name=display_name,
            system_instructions=system_instructions,
            topic_tags=topic_profile.get("tags", []),
        )

    def _compose_system(self, parent_agent: ConversationalAgent, topic_profile: Dict[str, Any]) -> str:
        theme = topic_profile.get("theme", "")
        style = topic_profile.get("style_guidelines", [])
        glossary = topic_profile.get("glossary", {})
        donts = topic_profile.get("donts", [])

        style_text = "\n".join(f"- {rule}" for rule in style) if style else ""
        glossary_text = "\n".join(f"- {k}: {v}" for k, v in glossary.items()) if glossary else ""
        donts_text = "\n".join(f"- {item}" for item in donts) if donts else ""

        return (
            f"Du bist ein spezialisierter Assistent, der thematisch an den bestehenden Agenten \"{parent_agent.display_name}\" anknüpft.\n"
            f"Übernimm Tonalität, Begriffsverwendung und Qualitätsstandards des Eltern-Agenten, bleibe jedoch auf das folgende Thema fokussiert.\n\n"
            f"Thema: {theme}\n\n"
            f"Stilrichtlinien:\n{style_text}\n\n"
            f"Glossar:\n{glossary_text}\n\n"
            f"No-Gos:\n{donts_text}\n\n"
            f"Wenn Informationen aus dem Eltern-Agenten-Kontext nötig sind, bleibe konsistent mit dessen Sichtweise.\n"
            f"Antworte kurz, präzise und auf Deutsch."
        ).strip()