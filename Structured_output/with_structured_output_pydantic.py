

from typing import TypedDict
from typing import Annotated,Optional,Literal
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field

load_dotenv()

model = ChatOpenAI(
    model="gpt-4.1",
    temperature=0
)


class Review(BaseModel):

    Key_themes: list[str] = Field(description="write down all the key themes discussed in a list")
    summary: str = Field(description="A breif summary of the review")
    sentiment : Literal ["pos","neg"]=Field(description="retuen sentimant of the review")
    pros: Optional[list[str]]=Field(default=None,description="write down all the pros")
    cons: Optional[list[str]]=Field(default=None,description="write down all the cons")
    name: Optional[str]=Field(default=None,description="write down name of the rreviewer")
    


structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    "The hardware is great but the software feels bloated."
)


print(result.name)
# print(result['summary'])
# print(result['sentiment'])
