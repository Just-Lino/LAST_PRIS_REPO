import streamlit as st
import pandas as pd
from src.models import Tour
from src.knowledge_graph import create_tour_graph
from src.logic import process_text_message

st.set_page_config(page_title="Турагент", layout="wide")
st.title("🌴 Турагент — Подбор идеального отдыха")

# Инициализация графа
if "graph" not in st.session_state:
    st.session_state.graph = create_tour_graph()

# Инициализация истории чата
if "messages" not in st.session_state:
    st.session_state.messages = []

# Боковая панель (фильтры)
st.sidebar.header("🔍 Быстрый подбор")

budget = st.sidebar.slider("Максимальный бюджет (₸)",
                           min_value=50000, max_value=500000, value=200000, step=10000)

visa = st.sidebar.checkbox("Нужна виза", value=False)

rest_type = st.sidebar.radio("Тип отдыха:", ["Любой", "Пляж", "Горы"], horizontal=True)

if st.sidebar.button("Найти туры по фильтрам"):
    st.session_state.messages.append({
        "role": "user",
        "content": f"Подбери тур: бюджет до {budget} ₸, виза: {'да' if visa else 'нет'}, тип: {rest_type}"
    })

# Отображение истории чата
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Поле ввода чата
if user_input := st.chat_input("Напишите ваш запрос (например: Хочу пляж до 150000 без визы)"):
    # Добавляем сообщение пользователя
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Получаем ответ от бота
    bot_response = process_text_message(user_input, st.session_state.graph)

    # Добавляем ответ бота
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    with st.chat_message("assistant"):
        st.markdown(bot_response)

# Простая таблица туров (временная)
st.subheader(" Пример доступных направлений")
data = {
    "Страна": ["Турция", "Таиланд", "Казахстан", "Грузия"],
    "Город": ["Анталия", "Пхукет", "Алматы", "Тбилиси"],
    "Отдых": ["Пляж", "Пляж", "Горы", "Горы"],
    "Бюджет от": [120000, 250000, 80000, 150000],
    "Виза": ["Нет", "Да", "Нет", "Нет"]
}
df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

st.caption("Пока это базовая версия. Далее добавим загрузку CSV, рекомендации и анализ фото.")