import streamlit as st
import itertools

st.title("Подбор комбинации")

colors = ["R", "G", "B", "Y", "P", "C"]
length = 6

if "possible" not in st.session_state:
    st.session_state.possible = list(itertools.product(colors, repeat=length))

st.write("Осталось вариантов:", len(st.session_state.possible))

guess = st.text_input("Введи комбинацию (например RGBYPC):")
exact = st.number_input("Точных совпадений", min_value=0, max_value=6)
color_only = st.number_input("Только цвет", min_value=0, max_value=6)

def check(guess, candidate):
    exact = sum(g == c for g, c in zip(guess, candidate))
    
    guess_counts = {c: guess.count(c) for c in set(guess)}
    cand_counts = {c: candidate.count(c) for c in set(candidate)}
    
    color_matches = sum(min(guess_counts.get(c, 0), cand_counts.get(c, 0)) for c in guess_counts)
    
    return exact, color_matches - exact

if st.button("Проверить"):
    new_possible = []
    for c in st.session_state.possible:
        if check(tuple(guess), c) == (exact, color_only):
            new_possible.append(c)
    
    st.session_state.possible = new_possible

if st.button("Подсказка"):
    if st.session_state.possible:
        st.write("Попробуй:", "".join(st.session_state.possible[0]))