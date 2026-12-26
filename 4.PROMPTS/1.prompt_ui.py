from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()
model = ChatOpenAI(model= 'gpt-5.4', temperature=0.3)

st.header('RESEARCH TOOL')

paper_input = st.selectbox("Select Research Paper Name", ["Select...", "Attention is all you need", "Bert: Pre-Training of deep bidirectional transformers", "GPT-3: Language Models are few-short learners", "Diffusion Models Beat GANs on Image Synthesis"])

style_input = st.selectbox("Select explanation style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"])

length_input = st.selectbox("Select explanation length", ["Short (1-2 paragraphs)", "Medium(3-5 paragraphs)", "Long (detailed explanation)"])

template = load_prompt('template.json')

if st.button('SUMMARISE'):
    chain = template | model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })

    st.write(result.content)