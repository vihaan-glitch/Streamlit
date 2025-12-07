import streamlit as st

# Set page config
st.set_page_config(page_title="My Homepage", page_icon="🏠", layout="wide")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "About", "Contact"])

# Home page
if page == "Home":
    st.title("Welcome to My Homepage 🏠")
    
    # Container 1
    with st.container():
        st.header("Section 1: Introduction")
        st.write("""
        This is the introduction section of your homepage. You can add text, images, or even videos here.
        """)
        if st.button("Click Me!"):
            st.success("You clicked the button in Section 1!")

    # Container 2
    with st.container():
        st.header("Section 2: Features")
        st.write("""
        Highlight some features or services here.
        """)
        col1, col2, col3 = st.columns(3)
        col1.button("Feature 1")
        col2.button("Feature 2")
        col3.button("Feature 3")
    
    # Container 3
    with st.container():
        st.header("Section 3: Get Started")
        st.write("Provide instructions or links for users to get started.")
        if st.button("Start Now"):
            st.info("Let's get started!")

# About page
elif page == "About":
    st.title("About Us")
    st.write("Here you can add information about your project or team.")

# Contact page
elif page == "Contact":
    st.title("Contact")
    st.write("Provide contact info or a contact form here.")


