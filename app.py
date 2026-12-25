
import streamlit as st
from model.predict import summarize_text


#PAGE CONFIG

st.set_page_config(
    page_title="Article Summarizer",
    layout="wide"
)


#  STYLE 
st.markdown("""
<style>
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #4A90E2;
}

.subtitle {
    text-align: center;
    color: gray;
    font-size: 18px;
}

.summary-box {
    background-color: #f0f5ff;
    padding: 20px;
    border-radius: 12px;
    color: #222;
    line-height: 1.8;
}
</style>
""", unsafe_allow_html=True)


# HEADER 

st.markdown(
    '<div class="main-title"> Article Summarizer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Summarize news articles and long texts'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


#ARTICLE INPUT

st.subheader("Enter Your Article")

article_text = st.text_area(
    "Paste your article here:",
    height=300,
    placeholder="Paste your news article "
)


#GENERATE SUMMARY

st.divider()

if st.button("Generate Summary", type="primary"):

    if not article_text.strip():

        st.warning("Please enter an article first")

    else:

        try:
            with st.spinner("generating your summary..."):

                summary = summarize_text(article_text)

            st.success("Summary generated successfully")

            st.subheader("Generated Summary")

            st.markdown(
                f'<div class="summary-box">{summary}</div>',
                unsafe_allow_html=True
            )

        except Exception as error:

            st.error(f"An error occurred: {error}")


# FOOTER 
st.divider()

st.caption(
    "Article Summarizer | Powered by T5"
)
