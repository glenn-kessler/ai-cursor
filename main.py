from agents.base_agent import ConversationalAgent
from agents.linked_agent import LinkedAgent
from agents.topic_profile_data import TOPIC_PROFILE


def demo() -> None:
    base_agent = ConversationalAgent(
        agent_id="base",
        display_name="Produkt-Assistent",
        system_instructions=(
            "Du bist der allgemeine Produkt-Assistent. Beantworte Fragen sachlich, höflich und konsistent. "
            "Antworte auf Deutsch."
        ),
        topic_tags=["produkt", "allgemein"],
    )

    linked_agent = LinkedAgent(
        agent_id="onboarding",
        display_name="Onboarding-Assistent",
        parent_agent=base_agent,
        topic_profile=TOPIC_PROFILE,
    )

    user_question = "Wie erstelle ich ein neues Konto und lade mein Team ein?"

    print("Base:")
    print(base_agent.generate_reply(user_question))
    print()

    print("Linked:")
    print(linked_agent.generate_reply(user_question))


if __name__ == "__main__":
    demo()