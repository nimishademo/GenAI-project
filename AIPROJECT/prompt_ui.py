# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# import streamlit as st
# load_dotenv()
# model = ChatOpenAI(
#     model="gpt-4.1",
#     temperature=0
# )

# st.header("Research Tool")

# user_input = st.text_input("Enter your prompt")

# if st.button("Summarize"):
#     result = model.invoke(user_input)
#     st.write(result.content)


#########dynamic prompt

# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate
# from dotenv import load_dotenv
# import streamlit as st

# # Load API key from .env
# load_dotenv()

# # Create model
# model = ChatOpenAI(
#     model="gpt-4.1",
#     temperature=0
# )

# # Streamlit title
# st.header("Research Tool")

# # Select research paper
# paper_input = st.selectbox(
#     "Select Research Paper Name",
#     [
#         "Select...",
#         "Attention Is All You Need",
#         "BERT: Pre-training of Deep Bidirectional Transformers",
#         "GPT-3: Language Models are Few-Shot Learners",
#         "Diffusion Models Beat GANs on Image Synthesis"
#     ]
# )

# # Select explanation style
# style_input = st.selectbox(
#     "Select Explanation Style",
#     [
#         "Beginner-Friendly",
#         "Technical",
#         "Code-Oriented",
#         "Mathematical"
#     ]
# )

# # Select explanation length
# length_input = st.selectbox(
#     "Select Explanation Length",
#     [
#         "Short (1-2 paragraphs)",
#         "Medium (3-5 paragraphs)",
#         "Long (detailed explanation)"
#     ]
# )

# #Create prompt template
# template= PromptTemplate(   
#      template = """
# Please summarize the research paper titled "{paper_input}" with the following specifications:

# Explanation Style: {style_input}
# Explanation Length: {length_input}

# 1. Mathematical Details:
#    - Include relevant mathematical equations if present in the paper.
#    - Explain the mathematical concepts using simple, intuitive explanations where applicable.

# 2. Analogies:
#    - Use relatable analogies to explain complex ideas.

# 3. Code Examples:
#    - Provide code examples where applicable.

# 4. Summary:
#    - Ensure the summary is clear, accurate, and aligned with the provided style and length.
# """

# input_variables=['paper_input','style_input','length_input']

# )
# #fill the placeholders

# prompt=template.invoke({
#     'paper_input':paper_input,
#     'style_input':style_input,
#     'length_input':length_input
# })

# # Summarize button
# if st.button("Summarize"):

  

#     result = model.invoke(prompt)

#     st.write(result.content)

##### prompt resuable


# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import PromptTemplate,load_prompt
# from dotenv import load_dotenv
# import streamlit as st

# # Load API key from .env
# load_dotenv()

# # Create model
# model = ChatOpenAI(
#     model="gpt-4.1",
#     temperature=0
# )

# # Streamlit title
# st.header("Research Tool")

# # Select research paper
# paper_input = st.selectbox(
#     "Select Research Paper Name",
#     [
#         "Select...",
#         "Attention Is All You Need",
#         "BERT: Pre-training of Deep Bidirectional Transformers",
#         "GPT-3: Language Models are Few-Shot Learners",
#         "Diffusion Models Beat GANs on Image Synthesis"
#     ]
# )

# # Select explanation style
# style_input = st.selectbox(
#     "Select Explanation Style",
#     [
#         "Beginner-Friendly",
#         "Technical",
#         "Code-Oriented",
#         "Mathematical"
#     ]
# )

# # Select explanation length
# length_input = st.selectbox(
#     "Select Explanation Length",
#     [
#         "Short (1-2 paragraphs)",
#         "Medium (3-5 paragraphs)",
#         "Long (detailed explanation)"
#     ]
# )

# template = load_prompt('template.json')

# #fill the placeholders

# prompt=template.invoke({
#     'paper_input':paper_input,
#     'style_input':style_input,
#     'length_input':length_input
# })

# # Summarize button
# if st.button("Summarize"):

  

#     result = model.invoke(prompt)

#     st.write(result.content)


#####using chain


from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate,load_prompt
from dotenv import load_dotenv
import streamlit as st

# Load API key from .env
load_dotenv()

# Create model
model = ChatOpenAI(
    model="gpt-4.1",
    temperature=0
)

# Streamlit title
st.header("Research Tool")

# Select research paper
paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Select...",
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

# Select explanation style
style_input = st.selectbox(
    "Select Explanation Style",
    [
        "Beginner-Friendly",
        "Technical",
        "Code-Oriented",
        "Mathematical"
    ]
)

# Select explanation length
length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

template = load_prompt('template.json')

#fill the placeholders

prompt=template.invoke({
    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input
})

# Summarize button
if st.button("Summarize"):
  chain = template | model
  result=chain.invoke({
    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input
})

#prompt=template.invoke()
  


st.write(result.content)





