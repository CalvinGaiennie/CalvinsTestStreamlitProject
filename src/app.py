import streamlit as st

def main():
    """
    Main Streamlit application
    """
    # Page configuration
    st.set_page_config(
        page_title="My Streamlit App",
        page_icon="🚀",
        layout="wide"
    )
    
    # Main content
    st.title("🚀 My Streamlit App")
    st.write("Start building your app here!")

if __name__ == "__main__":
    main() 