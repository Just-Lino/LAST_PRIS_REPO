import json
import os
from src.knowledge_graph import create_tour_graph, find_related


def load_rules():
    rules_path = os.path.join(os.path.dirname(__file__), "..", "data", "raw", "rules.json")
    if os.path.exists(rules_path):
        with open(rules_path, encoding='utf-8') as f:
            return json.load(f)
    return {"max_budget": 300000, "preferred_type": "beach"}


def process_text_message(text: str, graph=None):
    text = text.lower().strip()

    if "привет" in text or "здравствуй" in text:
        return "Привет! Я турагент. Расскажи, куда хочешь поехать? (пляж/горы, бюджет, виза)"

    # Простая обработка запроса
    response = "Я понял твой запрос: " + text + "\n\n"

    if graph:
        # Пример поиска
        if any(word in text for word in ["пляж", "море", "beach"]):
            related = find_related(graph, "beach")
            response += f"Рекомендую направления с пляжным отдыхом: {', '.join(related)}\n"

        if any(word in text for word in ["горы", "mountain"]):
            related = find_related(graph, "mountain")
            response += f"Горные направления: {', '.join(related)}\n"

    response += "\nНапиши более подробно: бюджет, нужна ли виза, пляж или горы?"
    return response