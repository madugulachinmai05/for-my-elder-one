import streamlit as st

st.set_page_config(page_title="Dear Akka 💗", page_icon="🌸")

st.markdown("""
<style>
.stApp {
    background-color: #ffe6f0;
}
h1, h2, h3, p {
    color: black;
    text-align: center;
}
.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

st.title("🌸 Dear Akka 💌")

st.markdown("""
<div class="card">
<h3>Hi Akka 🥺</h3>
<p>
Akka ninnu chala miss avutunna 💗 <br>
Nuvvu naaku world lo best akka. <br>
Nenu ekkada unna kuda nuvvu na heart lo untav 🌸
</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Akka answer these important questions 😌")

q1 = st.radio(
    "Who is your favorite little sister?",
    ["Chinmai", "Chinmai obviously", "Definitely Chinmai"]
)

q2 = st.radio(
    "Who is the cutest?",
    ["Chinmai", "Super cute Chinmai", "The cutest Chinmai"]
)

q3 = st.radio(
    "Who is the most beautiful?",
    ["Chinmai", "Pretty Chinmai", "Very beautiful Chinmai"]
)

q4 = st.radio(
    "Who do you miss the most?",
    ["Chinmai", "Only Chinmai", "Chinmai forever"]
)

q5 = st.radio(
    "Who loves Akka the most?",
    ["Chinmai", "Always Chinmai", "Your loving Chinmai"]
)

q6 = st.radio(
    "Who loves you the most in the whole world?",
    ["Chinmai", "Your little Chinmai", "Chinmai forever and ever"]
)

if st.button("Submit answers 💌"):
    st.balloons()
    st.success("Correct answers Akka 😌💗")

    st.markdown("""
    <div class="card">
    <p>
    Akka ninnu chala premistunna 💗 <br>
    Nuvvu naaku chala special. <br>
    Nenu konchem annoying aina kuda ninnu chala love chestha 🥺 <br><br>

    – Love, Chinmai 🌸
    </p>
    </div>
    """, unsafe_allow_html=True)
