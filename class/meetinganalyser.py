from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pydantic import BaseModel,Field

load_dotenv()

model =model= ChatOpenAI(model="gpt-4o-mini")

class Actionitems(BaseModel):
    owner:str = Field(description="Person responsible for task ")
    task:str = Field(description="Task need to be completed")
    deadline:str = Field(description="Deadline, or 'Not specified' if missing")

class Meetingminutes(BaseModel):
    meeting_topic : str =Field(description="Topic of meeting")
    meeting_summary :list[str] = Field(description="summary of the meeting")
    discussion_points :list[str] = Field(description="discussion point in meeting")
    decisions :list[str] = Field(description="Descesion made during the meeting")
    action_items:list[Actionitems] = Field(description="Tasks assigned to people with deadlines")

structured_output = model.with_structured_output(Meetingminutes)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert meeting minutes assistant.

        Analyze the meeting transcript and extract:

        1. Meeting topic
        2. Meeting summary
        3. Key discussion points
        4. Decisions
        5. Action items with owners and deadlines

        Important rules:
        - Use only information from the transcript.
        - Do not invent names, tasks, or deadlines.
        If an owner or deadline is missing, write 'Not specified'.
        - Keep the summary clear and concise.
        """
    ),
    (
        "human",
        """
        Analyze the following meeting transcript:

        {transcript}
        """
    )
])

chain = prompt |structured_output

with open("meeting.txt","r",encoding="utf-8") as file:
    transcript = file.read()

res = chain.invoke({"transcript":"transcript"})

print(res.meeting_topic)

print(res.meeting_summary)

for point in res.discussion_points:
    print("-", point)

for decision in res.decisions:
    print("-", decision)