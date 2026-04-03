import streamlit as st

def main():
    st.set_page_config(page_title="Project Details Form", layout="centered")
    
    # Custom CSS to style the SAVE button as red
    st.markdown("""
        <style>
        .stButton > button {
            background-color: #dc3545;
            color: white;
            border: none;
        }
        .stButton > button:hover {
            background-color: #c82333;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.title("Project Details Form")
    
    with st.form("project_details_form"):
        # Type Of Project - Dropdown
        project_type = st.selectbox(
            "Type Of Project",
            options=["Research", "Development", "Other"],
            index=0  # "Research" is selected
        )
        
        # Title (100 Characters)
        title = st.text_input(
            "Title (100 Characters)",
            value="AI Mental Health Therapist - LLM Based ChatBot",
            max_chars=100
        )
        
        # Domain/Research Vertical (50 Characters)
        domain = st.text_input(
            "Domain/Research Vertical (50 Characters)",
            value="Mental Health",
            max_chars=50
        )
        
        # Pre-Aquired skill (list 5 skills, 100 Characters)
        pre_acquired_skills = st.text_input(
            "Pre-Aquired skill (list 5 skills, 100 Characters)",
            value="Python, Twilio, OpenAI, Streamlit, Langchain, Langraph, LLM.",
            max_chars=100
        )
        
        # Description (500 Characters)
        description = st.text_area(
            "Description (500 Characters)",
            value="An AI-powered mental health therapist chatbot built using Large Language Models (LLMs). The system leverages OpenAI's GPT models, Langchain, and Langraph frameworks to provide conversational mental health support. The application is developed using Python with Streamlit for the frontend interface and integrates with Twilio for communication capabilities. The chatbot is designed to offer empathetic, supportive conversations to users seeking mental health assistance, utilizing advanced natural language processing to understand and respond to user concerns appropriately.",
            max_chars=500,
            height=100
        )
        
        # Objective
        objective = st.text_area(
            "Objective",
            value="To develop an AI-powered mental health support system that provides accessible, empathetic, and effective conversational therapy using advanced LLM technology. The objective is to create a chatbot that can understand user emotions, provide appropriate mental health guidance, and offer support 24/7, making mental health assistance more accessible to those in need.",
            height=100
        )
        
        # Group Size - Dropdown
        group_size = st.selectbox(
            "Group Size",
            options=["1", "2", "3", "4", "5+"],
            index=0  # "1" is selected
        )
        
        # SAVE Button
        submitted = st.form_submit_button("SAVE", type="primary")
        
        if submitted:
            st.success("Project details saved successfully!")
            st.json({
                "Type Of Project": project_type,
                "Title": title,
                "Domain/Research Vertical": domain,
                "Pre-Aquired skill": pre_acquired_skills,
                "Description": description,
                "Objective": objective,
                "Group Size": group_size
            })


if __name__ == "__main__":
    main()
