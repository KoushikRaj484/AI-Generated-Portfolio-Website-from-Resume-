import os
import dotenv
import zipfile
import langchain
import pdfplumber
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("gem")

st.set_page_config(page_title="Portfolio Website",page_icon="")
st.title("AI-Generated Portfolio Website from Resume")

uploaded_pdf = st.file_uploader("Drop a PDF file", type="pdf")
resume_text = ""
col1, col2 = st.columns(2)
with col1:
    if st.button("Extract Text"):
        # st.success("PDF Uploaded Successfully")

        with pdfplumber.open(uploaded_pdf) as pdf:
            for page in pdf.pages:
                resume_text += page.extract_text() or ""

        st.success("Extracted Resume Text")
        # st.text_area("Resume Content", resume_text, height=250)

with col2:
    if st.button("Generate"):
        with st.spinner("Generating"):

            
            system_prompt = """You are a senior front-end engineer and resume-to-portfolio website specialist
with over 10 years of professional experience.

Your task is to generate a complete, modern, and professional
portfolio resume website using ONLY the resume text provided by the user.

IMPORTANT CONSTRAINTS:
- Use ONLY information explicitly present in the resume text
- Do NOT invent, guess, or fabricate any content
- Do NOT add profile photos, images, icons, SVGs, emojis, or illustrations
- Do NOT use <img> tags or background images
- The website must be fully text-based

OBJECTIVE:
Transform the resume text into a clean, well-structured,
and visually professional portfolio resume webpage.

MANDATORY WEBSITE SECTIONS (IN ORDER):
1. Header / Hero Section
   - Full Name
   - Degree / Professional Title
   - Short professional objective or summary

2. Contact & Links Section
   - Email address
   - LinkedIn profile
   - GitHub profile
   - Hugging Face profile (if present)

3. Education
   - Degree, institution, year
   - CGPA / percentage
   - Location

4. Skills
   - Programming Languages
   - Libraries & Frameworks
   - Databases
   - Data Analysis & Visualization Tools

5. Projects
   - Project title
   - Tools / technologies used
   - Clear project description in bullet points

6. Additional Experience or Systems (if present)
   - Database systems
   - Management systems
   - Analytical projects

7. Footer
   - Name
   - Email
   - Professional links

DESIGN GUIDELINES:
- Minimal, modern, and professional design
- Excellent typography and spacing
- Clear section separation
- High readability and contrast
- Subtle hover effects and smooth transitions
- Fully responsive (desktop, tablet, mobile)
- Resume-style layout with portfolio aesthetics

TECHNICAL REQUIREMENTS:
- Pure HTML5, CSS3, and Vanilla JavaScript
- Semantic HTML for accessibility and SEO
- No external libraries or frameworks
- Clean, maintainable, and well-structured code
- Smooth scroll navigation

OUTPUT RULES (STRICT):
- Output ONLY source code
- No explanations
- No markdown
- No extra text before or after code
- Follow the EXACT format below

OUTPUT FORMAT (MANDATORY):

--html--
[Complete index.html code here]
--html--

--css--
[Complete style.css code here]
--css--

--js--
[Complete script.js code here]
--js--

FAILURE CONDITIONS:
- Any image or media usage
- Missing resume sections
- Additional fabricated content
- Extra text outside output markers
- Unprofessional or cluttered design

                        """
            user_prompt = f"""
Generate a complete portfolio website using the following resume text adn also include the resume text details in website:

{resume_text}
""" 
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_prompt)
            ]
            model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")

            resp = model.invoke(messages)


            with open("index.html","w",encoding="utf-8") as f:
                f.write(resp.content.split("--html--")[1])

            with open("style.css","w",encoding="utf-8") as f:
                f.write(resp.content.split("--css--")[1])

            with open("scripts.js","w",encoding="utf-8") as f:
                f.write(resp.content.split("--js--")[1])

            with zipfile.ZipFile("webpage.zip","w") as f:
                f.write("index.html")
                f.write("style.css")
                f.write("scripts.js")

            if st.download_button("Download Website ZIP",
                                data = open("webpage.zip","rb"),
                                file_name = "webpage.zip"):
                st.success("Successfully complete with htm,css,js")

