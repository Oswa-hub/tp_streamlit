import streamlit as st
import numpy as np
import pandas as pd

st.title("Hello World")

# un champ de saisie de texte
x = st.text_input("Favorite Movie?")

if x:
    st.write(f"Your favorite movie is: {x}")

# Création Bouton
if st.button("Click Me"):
    st.success("Button clicked!")

# Markdown
st.write("## This is H2")
st.markdown("*Streamlit* is **really** ***cool***")

# Travailler avec des données
# Representer des données aléatoire sous forme de graphique
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

st.write(chart_data)
st.bar_chart(chart_data)
st.line_chart(chart_data)