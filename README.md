## Agenten: separater Agent, thematisch verknüpft

- Hinweis: Funktioniert ohne API-Key mit Dummy-Antworten. Mit OpenAI-API-Key nutzt der Code ein echtes Modell.

### Setup
1. Optional: `.env` anlegen (siehe `.env.example`) – keine zusätzlichen Python-Pakete notwendig
2. Abhängigkeiten installieren:
   ```bash
   pip install -r requirements.txt
   ```
3. Demo ausführen:
   ```bash
   python main.py
   ```

### Struktur
- `agents/base_agent.py`: Einfacher, allgemeiner Agent
- `agents/linked_agent.py`: Separater Agent, der in Tonalität und Begrifflichkeit an den Eltern-Agenten anknüpft
- `agents/topic_profile_data.py`: Themenprofil als Python-Dict (keine Zusatzpakete nötig)
- `llm.py`: LLM-Wrapper (OpenAI oder Dummy)
- `config.py`: Konfiguration / ENV
- `main.py`: Minimalbeispiel

### Wie thematisch verknüpfen?
- Passe das Themenprofil in `agents/topic_profile.yaml` an (z. B. `theme`, `style_guidelines`, `glossary`).
- Der verknüpfte Agent übernimmt Tonalität und Konsistenz des Eltern-Agenten, bleibt aber auf das definierte Thema fokussiert.

### Umstellung auf echtes LLM
- Trage `OPENAI_API_KEY` in `.env` ein oder als Umgebungsvariable
- Optional `OPENAI_MODEL` (Standard: `gpt-4o-mini`)