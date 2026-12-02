from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from  langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel,Field

load_dotenv()

model =ChatOpenAI(model="gpt-4o-mini")

class Resumeanalysis(BaseModel):
    candidate_skills : list[str] = Field(description = "skill found in resume")
    experience_summary : str = Field(description="summary of candidate experience")
    qualification : list[str] = Field(description="Educational Qualification")
    matching_skills :list[str] = Field(description="skill matching with job description")
    interview_questions: list[str] = Field(description="Five relevant interview questions"
    )
structured_output = model.with_structured_output(Resumeanalysis)

with open("Resume.txt","r",encoding ="utf-8") as file:
    Resume = file.read()

with open("job_description.txt","r",encoding="utf-8") as file:
    job_description = file.read()


prompt = ChatPromptTemplate.from_template("""
You are an experienced technical recruiter.

Analyse the candidate resume against the job description.

Resume:
{Resume}

Job Description:
{job_description}

Identify:

1. Candidate skills
2. Experience summary
3. Educational qualifications
4. Skills matching the job
5. Missing or unproven required skills
6. Five relevant interview questions

Use only information provided in the resume and job description.

Do not invent qualifications or experience.

Return the result in the requested structured format.

"""
)

chain = prompt | structured_output

res =chain.invoke({"Resume":Resume,"job_description":job_description})

print("\n candidate skills:")

for skill in res.candidate_skills:
    print(skill)

print("\nExperience Summary:")

print(res.experience_summary)


print("\nQualifications:")

for qualification in res.qualification:
    print("-", qualification)


print("\nMatching Skills:")

for skill in res.matching_skills:
    print("-", skill)
