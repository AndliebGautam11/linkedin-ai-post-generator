import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

# -------------------- Page Configuration -------------------- #
st.set_page_config(
    page_title="LinkedIn AI Post Generator",
    page_icon="🚀",
    layout="wide")
st.markdown("""
<style>

/* Background */
.stApp{
background:
radial-gradient(circle at top left,#2563eb33 0%,transparent 35%),
radial-gradient(circle at bottom right,#9333ea33 0%,transparent 30%),
linear-gradient(135deg,#020617,#0f172a,#111827);
}

/* Main container */
.block-container{
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Buttons */
.stButton > button{
    width:100%;
    background: linear-gradient(90deg,#2563EB,#3B82F6);
    color:white;
    border:none;
    border-radius:12px;
    height:50px;
    font-size:17px;
    font-weight:bold;
}

.stButton > button:hover{
    background: linear-gradient(90deg,#1D4ED8,#2563EB);
    transform:scale(1.02);
    transition:0.3s;
}

/* Select boxes */
div[data-baseweb="select"]{
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)


# Options
length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]


def main():

    st.title("🚀 LinkedIn AI Post Generator")
    st.markdown(
        "Generate engaging and professional LinkedIn posts in seconds using AI."
    )

    st.divider()

    fs = FewShotPosts()
    tags = fs.get_tags()

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        with col1:
            selected_tag = st.selectbox(
                "📌 Topic",
                tags
            )

        with col2:
            selected_length = st.selectbox(
                "📏 Length",
                length_options
            )

        with col3:
            selected_language = st.selectbox(
                "🌍 Language",
                language_options
            )

        st.write("")

        if st.button("✨ Generate Post", use_container_width=True):

            with st.spinner("Generating your LinkedIn post..."):

                post = generate_post(
                    selected_length,
                    selected_language,
                    selected_tag
                )

            st.success("Post generated successfully!")

            st.subheader("Generated Post")

            st.text_area(
                "",
                value=post,
                height=350
            )

            st.write(f"**Characters:** {len(post)}")
            st.write(f"**Words:** {len(post.split())}")


if __name__ == "__main__":
    main()