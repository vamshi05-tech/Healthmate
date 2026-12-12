import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
load_dotenv()


load_dotenv()

st.set_page_config(
    page_title="HealthMate - Health Dashboard",
    layout="wide"
)
page_bg = """
<style>
.stApp {
    background: linear-gradient(rgba(200,200,200,0.6), rgba(250,250,250,0.8)),
    url("https://images.openai.com/static-rsc-4/MxC_T4iy1GXr8ilCeBgzR8tfoUDgeyMLJoMz0dGWNA3QJdoRYSN1S42H0-2RUNTkjpSMvIy-HRf6H7bJ-HVdoFN1gE9Xhq0CcxVVG9wlCfiwTY0od38vNcCsscLxdTCbSAXKPrgyQ57rEVK4F1SWU4R8YYy1ufXXRpqbEW_Iz2YRQrLVfOE3VdcFanL5zZHm?purpose=fullsize");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

/* Header styling */
h1, h2, h3 {
    color: #0b3d91;
}

/* Card style */
.card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
}
</style>
"""
st.image("https://p.urbanpro.com/tv-prod/auth/photo/3789866-large.png",width=150)

st.markdown(page_bg, unsafe_allow_html=True)
st.title("🌿 HealthMate AI- Intelligent Health & Wellness Assistant")
st.subheader("💬 Get Health Guidance")

with open('HealthMateTemplate.txt','r',encoding="utf-8") as file:
    template = file.read()


Prompt = ChatPromptTemplate([('system',template),
                     ('human',"{question}")])  


user_input = st.text_input("Describe your health concern or ask a question:")


model = ChatOpenAI(model = 'gpt-5.4-mini')
chain = Prompt | model 

if st.button("Ask HealthMate"):
    response= chain.invoke({"question": user_input})
    st.write(response.content)


st.markdown("---")
st.caption("⚠️ HealthMate provides general wellness information only and is not a substitute for medical advice.")