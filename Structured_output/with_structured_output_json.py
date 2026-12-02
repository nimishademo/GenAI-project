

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


json_schema={
  "title": "Review",
  "type": "object",
  "properties": {
    "key_themes": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Write down all the key themes discussed in the review in a list"
    },
    "summary": {
      "type": "string",
      "description": "A brief summary of the review"
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg", "neutral"],
      "description": "Return sentiment of the review either negative, positive or neutral"
    },
    "pros": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the pros inside a list"
    },
    "cons": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the cons inside a list"
    }
  },
  "required": [
    "key_themes",
    "summary",
    "sentiment",
    "pros",
    "cons"
  ]
}


structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke(
    "The hardware is great but the software feels bloated."
)


print(result.name)
# print(result['summary'])
# print(result['sentiment'])
