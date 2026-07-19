import os
import streamlit as st

from constants import openai_key

from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# OpenAI API Key
os.environ["OPENAI_API_KEY"] = openai_key

# Streamlit UI
st.title("Celebrity Search Results")

input_text = st.text_input("Search the topic you want")

# LLM
llm = OpenAI(
    model="gpt-3.5-turbo-instruct",
    temperature=0.8
)

parser = StrOutputParser()


# Chain 1


person_prompt = PromptTemplate.from_template(
    "Tell me about celebrity {name}"
)

person_chain = person_prompt | llm | parser

# Chain 2


dob_prompt = PromptTemplate.from_template(
    "When was {person} born?"
)

dob_chain = dob_prompt | llm | parser


# Chain 3


events_prompt = PromptTemplate.from_template(
    "Mention 5 major events that happened around {dob} in the world."
)

events_chain = events_prompt | llm | parser


# Execute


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

    st.subheader("Celebrity")

    st.write(person)

    st.subheader("Date of Birth")

    st.write(dob)

    st.subheader("Major Events")

    st.write(events)

    with st.expander("Person Details"):
        st.info(person)

    with st.expander("Major Events"):
        st.info(events)