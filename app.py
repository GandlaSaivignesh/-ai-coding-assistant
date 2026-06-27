import streamlit as st
from assistant import generate_response

st.set_page_config(
    page_title="AI Coding Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Coding Assistant")
st.markdown("---")

st.sidebar.header("Configuration")
st.sidebar.info(
    "Make sure to set your API_KEY in the .env file before using this application."
)

task_type = st.selectbox(
    "Select Task",
    ["Generate Code", "Explain Code", "Detect Bugs", "Convert Code", "Generate Documentation", "Generate Unit Tests"],
    label_visibility="visible"
)

user_input = st.text_area(
    "Enter your prompt or code",
    height=200,
    placeholder="Type your request here...",
    label_visibility="visible"
)

source_language = None
target_language = None

if task_type == "Convert Code":
    col1, col2 = st.columns(2)
    with col1:
        source_language = st.text_input("Source Language", placeholder="e.g., Python")
    with col2:
        target_language = st.text_input("Target Language", placeholder="e.g., JavaScript")

task_mapping = {
    "Generate Code": "generate",
    "Explain Code": "explain",
    "Detect Bugs": "debug",
    "Convert Code": "convert",
    "Generate Documentation": "docs",
    "Generate Unit Tests": "tests"
}

if st.button("🚀 Generate", type="primary"):
    if not user_input:
        st.warning("Please enter a prompt or code.")
    else:
        with st.spinner("Processing your request..."):
            task = task_mapping[task_type]
            response = generate_response(
                user_input,
                task,
                source_language,
                target_language
            )
            
            st.subheader("Response")
            st.code(response, language="python" if task != "convert" else None)

st.markdown("---")
st.markdown("### Features")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("✅ **Code Generation**")
    st.markdown("✅ **Code Explanation**")
with col2:
    st.markdown("✅ **Bug Detection**")
    st.markdown("✅ **Code Conversion**")
with col3:
    st.markdown("✅ **Documentation**")
    st.markdown("✅ **Unit Tests**")

st.markdown("---")
st.markdown("### Example Prompts")
with st.expander("Click to see examples"):
    st.markdown("**Generate Code:**")
    st.code("Write a Python function to check if a number is prime.")
    
    st.markdown("**Explain Code:**")
    st.code("for i in range(5): print(i)")
    
    st.markdown("**Detect Bugs:**")
    st.code("numbers = [1,2,3]; print(numbers[5])")
    
    st.markdown("**Convert Code:**")
    st.code("Convert this Python list comprehension to JavaScript: [x**2 for x in range(10)]")
    
    st.markdown("**Generate Documentation:**")
    st.code("def calculate_area(length, width): return length * width")
    
    st.markdown("**Generate Unit Tests:**")
    st.code("def is_even(num): return num % 2 == 0")
