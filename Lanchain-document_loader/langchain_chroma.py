from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

####create langchain document for all the players

doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history. Known for his aggressive batting style ...",
    metadata={"team": "Royal Challengers Bangalore"}
)

doc2 = Document(
    page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles. He's known for his ...",
    metadata={"team": "Mumbai Indians"}
)

doc3 = Document(
    page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles. His finishing skills, wicket ...",
    metadata={"team": "Chennai Super Kings"}
)

doc4 = Document(
    page_content="... in T20 cricket. Playing for Mumbai Indians, he is known ...",
    metadata={"team": "Mumbai Indians"}
)

docs =[doc1,doc2,doc3,doc4]

vector_store =Chroma(
    embedding_function = OpenAIEmbeddings(),
    persist_directory ='my_chroma_db',
    collection_name ='sample'

)
####add documents


