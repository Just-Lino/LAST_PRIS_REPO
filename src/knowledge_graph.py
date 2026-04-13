import networkx as nx

def create_tour_graph() -> nx.Graph:
    G = nx.Graph()

    # Узлы
    countries = ["Турция", "Таиланд", "Казахстан", "ОАЭ", "Грузия", "Индонезия"]
    cities = ["Анталия", "Пхукет", "Алматы", "Дубай", "Тбилиси", "Бали"]
    rest_types = ["beach", "mountain"]
    visa_status = ["visa_yes", "visa_no"]

    G.add_nodes_from(countries, type="country")
    G.add_nodes_from(cities, type="city")
    G.add_nodes_from(rest_types, type="rest_type")
    G.add_nodes_from(visa_status, type="visa")

    # Связи
    edges = [
        ("Турция", "Анталия"),
        ("Таиланд", "Пхукет"),
        ("Казахстан", "Алматы"),
        ("ОАЭ", "Дубай"),
        ("Грузия", "Тбилиси"),
        ("Индонезия", "Бали"),

        ("Анталия", "beach"),
        ("Пхукет", "beach"),
        ("Бали", "beach"),
        ("Алматы", "mountain"),
        ("Тбилиси", "mountain"),

        ("Турция", "visa_no"),
        ("Казахстан", "visa_no"),
        ("Грузия", "visa_no"),
        ("Таиланд", "visa_yes"),
        ("ОАЭ", "visa_yes"),
        ("Индонезия", "visa_yes"),
    ]

    G.add_edges_from(edges)
    return G


def find_related(graph, node: str):
    if node not in graph:
        return []
    return list(graph.neighbors(node))