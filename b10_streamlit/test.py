import streamlit as st
import pandas as pd

st.write("Hello world from test.py!")

df = pd.DataFrame(
    {
        # "country": ["United States", "Canada", "United Kingdom", "Australia"],
        # "title": ["Movie A", "Movie B", "Movie C", "Movie D"],
        # "rating": [5, 4, 3, 4]
        "category": ["Electronics", "Clothing", "Home & Kitchen", "Books"],
        "sales": [1500, 1200, 800, 600],
    }
)

# st.line_chart(df, x="rating", y="country")

# number = st.slider("Pick a number", 50, 1000)
# st.write(number)

# file = st.file_uploader("Pick a file")
# st.write(file)

st.bar_chart(df, x="category", y="sales")
