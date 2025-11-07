import streamlit as st
import os
import json
import requests
import docx2txt
import PyPDF2 as pdf
from dotenv import load_dotenv
from streamlit_lottie import st_lottie
from langchain_openai.chat_models import ChatOpenAI
import time
import httpx
import re
import json
# Load environment variables from a .env file
load_dotenv()

# Configure the generative AI model with the Google API key
api_key = os.getenv("OPENAI_API_KEY")



client = httpx.Client(verify=False)

# Set up the model configuration for text generation
generation_config = {
    "temperature": 0.4,
    "top_p": 1,
    "top_k": 32,
    "max_tokens": 4096,
}

# Initialize the ChatOpenAI client for your GenAI lab
llm = ChatOpenAI(
    base_url="https://genailab.tcs.in",  # internal GenAI endpoint
    model="azure_ai/genailab-maas-DeepSeek-V3-0324",
    api_key=os.getenv("CUSTOM_API_KEY"),
    http_client=client,
    temperature=generation_config["temperature"]
)



def generate_response_from_openai(input_text):
    """
    Generate text response from GenAI model hosted at TCS endpoint.
    """
    try:
        # Create the chat messages
        messages = [
            {"role": "system", "content": "You are a helpful assistant that provides safe and concise responses."},
            {"role": "user", "content": input_text},
        ]

        # Generate response using LangChain’s ChatOpenAI wrapper
        response = llm.invoke(messages)

        # Return the output content
        return response.content

    except Exception as e:
        return f"Error: {str(e)}"



def extract_text_from_pdf_file(uploaded_file):
    # Use PdfReader to read the text content from a PDF file
    pdf_reader = pdf.PdfReader(uploaded_file)
    text_content = ""
    for page in pdf_reader.pages:
        text_content += str(page.extract_text())
    return text_content

def extract_text_from_docx_file(uploaded_file):
    # Use docx2txt to extract text from a DOCX file
    return docx2txt.process(uploaded_file)

# Prompt Template
input_prompt_template = """
As an experienced Applicant Tracking System (ATS) analyst,
with profound knowledge in technology, software engineering, data science, full stack web development, cloud enginner, 
cloud developers, devops engineer and big data engineering, your role involves evaluating resumes against job descriptions.
Recognizing the competitive job market, provide top-notch assistance for resume improvement.
Your goal is to analyze the resume against the given job description, 
assign a percentage match based on key criteria, and pinpoint missing keywords accurately.
resume:{text}
description:{job_description}
I want the response in one single string having the structure
{{"Job Description Match":"%","Missing Keywords":"","Candidate Summary":"","Experience":""}}
"""

# Streamlit app
# Initialize Streamlit app



def parse_match_percentage(response_text):
    # Try JSON parsing
    try:
        data = json.loads(response_text)
        return data.get("Job Description Match", "0%")
    except:
        # If not JSON, try regex pattern
        match = re.search(r'"Job Description Match"\s*:\s*"(\d+%)"', response_text)
        if match:
            return match.group(1)
        else:
            # Default value if nothing found
            return "0%"

def load_lottiefile(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)
    
def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200: 
        return None
    return r.json() 

lottie_checking = load_lottiefile("assests/checking.json")
 
# lottie_notmatched = load_lottiefile("assests/notmatched.json")
# lottie_matched = load_lottiefile("assests/matched.json")

st.set_page_config(page_title="ATS Resume Pro")

st.title("Track My Resume" + ":sunglasses:")
st.markdown('<style>h1{color: orange; text-align: center; font-family:POPPINS}</style>', unsafe_allow_html=True)

st.text(" \n")
st.text(" \n")
st.text(" \n")


job_description = st.text_area("Paste the Job Description",height=300)
uploaded_file = st.file_uploader("Upload Your Resume", type=["pdf", "docx"], help="Please upload a PDF or DOCX file")

if uploaded_file is not None:
    st.markdown('<h8 style="color: lightgreen;text-align: center;">File uploaded successfully!</h8>', unsafe_allow_html=True)
else:
    st.markdown('<h8 style="color: red;text-align: center;">Please upload your Resume!</h8>', unsafe_allow_html=True)
    
    
st.text(" \n")
st.text(" \n")
st.text(" \n")    

col1, col2, col3 = st.columns([4,4,2])

with col1:
    submit_button = st.button("Check ATS Result")
with col2:
    submit_button1 = st.button("Check Score")
with col3:
    submit_button2 = st.button("How it Works?")
    

if submit_button:   
    
    if uploaded_file is not None:
        st.text(" \n")
        st.text(" \n")
        st.text(" \n")  
        st.lottie(
            lottie_checking,
            speed=1,
            loop=True,
            quality="low",
            height="200px",
            width="200px",
            key=None,
        )
        if uploaded_file.type == "application/pdf":
            resume_text = extract_text_from_pdf_file(uploaded_file)
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            resume_text = extract_text_from_docx_file(uploaded_file)
        response_text = generate_response_from_openai(input_prompt_template.format(text=resume_text, job_description=job_description))


        
        # Extract Job Description Match percentage from the response
        match_percentage_str = parse_match_percentage(response_text)
        # Remove percentage symbol and convert to float
        match_percentage = float(match_percentage_str.rstrip('%'))
        
        #st.subheader("ATS Evaluation Result:")
        st.markdown('<h3 style="color: yellow;text-align: left;">ATS Evaluation Result</h3>', unsafe_allow_html=True)
        

        # Display message based on Job Description Match percentage
        if match_percentage >= 80:
            st.markdown('<p style="color: green;font-size: 20px;text-align: left;">Move forward with hiring</p>', unsafe_allow_html=True)
        
            
        else:
            st.markdown('<p style="color: lightgreen;font-size: 20px;text-align: left;">Profile Matched!</p>', unsafe_allow_html=True)
            
        #st.write(response_text)
    else:
        st.text(" \n")
        st.text(" \n")
        st.markdown('<h6 style="color: red;text-align: center;">Please upload your Resume!</h6>', unsafe_allow_html=True)
    
elif submit_button1:  
    if uploaded_file is not None:
        st.lottie(
            lottie_checking,
            speed=1,
            loop=True,
            quality="low",
            height="200px",
            width="200px",
            key=None,
        ) 
        if uploaded_file.type == "application/pdf":
            resume_text = extract_text_from_pdf_file(uploaded_file)
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            resume_text = extract_text_from_docx_file(uploaded_file)
        response_text = generate_response_from_openai(input_prompt_template.format(text=resume_text, job_description=job_description))

        # Extract Job Description Match percentage from the response
        match_percentage_str = response_text.split('"Job Description Match":"')[1].split('"')[0] 
        
        st.markdown('<h3 style="color: yellow; text-align: left;">Your ATS Score</h3>', unsafe_allow_html=True)
        
        st.write(f"<div style='text-align:left; font-family: sans-serif; font-size: 20px;'>{match_percentage_str}</div>", unsafe_allow_html=True)
    else:
        st.text(" \n")
        st.text(" \n")
        st.markdown('<h6 style="color: red;text-align: center;">Please upload your Resume!</h6>', unsafe_allow_html=True)        
    
elif submit_button2:
    st.lottie(
            lottie_checking,
            speed=1,
            loop=True,
            quality="low",
            height="200px",
            width="200px",
            key=None,
        ) 
    
    
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")
st.text(" \n")

footer="""<style>
a:link , a:visited{
color: yellow;
background-color: transparent;
text-decoration: underline;
}

a:hover,  a:active {
color: red;
background-color: transparent;
text-decoration: underline;
}

.footer {
position: Bottom;
left: 0;
bottom: 0;
width: 100%;
background-color: transparent;
color: white;
text-align: center;
}
</style>
<div class="footer">
</div>
"""
st.markdown(footer,unsafe_allow_html=True)