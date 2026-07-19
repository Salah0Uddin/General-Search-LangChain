import os
import streamlit as st
from dotenv import load_dotenv

from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env
load_dotenv()

# Get OpenAI API Key
openai_key = os.getenv("OPENAI_API_KEY")

# Streamlit UI
st.title("Celebrity Search Results")

input_text = st.text_input("Search the topic you want")

# Create LLM
llm = OpenAI(
    model="gpt-3.5-turbo-instruct",
    temperature=0.8,
    api_key=openai_key
)

# Output parser
parser = StrOutputParser()

# -------------------------------
# Chain 1: Celebrity Information
# -------------------------------

person_prompt = PromptTemplate.from_template(
    """
    Tell me about the celebrity {name}.

    Include:
    - Full Name
    - Nationality
    - Profession
    - Short Biography
    """
)

person_chain = person_prompt | llm | parser

# -------------------------------
# Chain 2: Date of Birth
# -------------------------------

dob_prompt = PromptTemplate.from_template(
    """
    What is the date of birth of {person}?
    Return only the birth date.
    """
)

dob_chain = dob_prompt | llm | parser

# -------------------------------
# Chain 3: Major Events
# -------------------------------

events_prompt = PromptTemplate.from_template(
    """
    Mention five important world events that happened around {dob}.
    """
)

events_chain = events_prompt | llm | parser

# -------------------------------
# Execute Chains
# -------------------------------

if input_text:

    # Step 1
    person = person_chain.invoke(
        {"name": input_text}
    )

    # Step 2
    dob = dob_chain.invoke(
        {"person": person}
    )

    # Step 3
    events = events_chain.invoke(
        {"dob": dob}
    )

    st.success("Results Generated Successfully!")

    with st.expander("👤 Celebrity Details", expanded=True):
        st.write(person)

    with st.expander("🎂 Date of Birth", expanded=True):
        st.write(dob)

    with st.expander("🌍 Major World Events", expanded=True):
        st.write(events)