
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import Docx2txtLoader
import pandas as pd
from pydantic import BaseModel, Field
from typing import Literal, List


# --------------------------------
# STEP 1: Load Environment Variables
# --------------------------------

load_dotenv()


# --------------------------------
# STEP 2: Initialize LLM
# --------------------------------

model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# --------------------------------
# STEP 3: Define Pydantic Schema
# --------------------------------

class Testcase(BaseModel):

    testcase_id: str = Field(
        description="Unique test case ID"
    )

    requirement_id: str = Field(
        description="Requirement ID from the document. Use Not Specified if unavailable."
    )

    test_scenario: str = Field(
        description="Short description of the test scenario"
    )

    test_case_type: Literal[
        "positive", "negative", "Boundary", "Edge"
    ] = Field(
        description="Category of the test case"
    )

    preconditions: str = Field(
        description="Conditions required before execution"
    )

    test_steps: List[str] = Field(
        description="Step-by-step test execution instructions"
    )

    test_data: str = Field(
        description="Input data required for testing"
    )

    expected_result: str = Field(
        description="Expected system behavior"
    )

    priority: Literal[
        "High", "Medium", "Low"
    ] = Field(
        description="Test case priority"
    )


class TestCaseResponse(BaseModel):

    test_cases: List[Testcase] = Field(
        description="List of generated test cases"
    )


# --------------------------------
# STEP 4: Structured Output
# --------------------------------

structured_output = model.with_structured_output(
    TestCaseResponse
)


# --------------------------------
# STEP 5: Create Prompt Template
# --------------------------------

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an experienced Senior QA Engineer
        working in a fintech and digital payments product company.

        Your task is to analyze software requirements
        and generate comprehensive test cases.

        Instructions:

        1. Generate positive test cases.
        2. Generate negative test cases.
        3. Generate boundary test cases wherever applicable.
        4. Generate edge test cases wherever applicable.
        5. Include detailed test execution steps.
        6. Include realistic test data.
        7. Include clear expected results.
        8. Assign High, Medium or Low priority.
        9. Use requirement IDs if they are explicitly available.
        10. Never invent requirement IDs.
        11. Do not assume functionality that is not mentioned.
        12. If a requirement is ambiguous, identify the ambiguity
            in the scenario or expected result.
        13. Avoid duplicate test cases.
        14. Generate test cases only from the provided requirements.

        Return structured output according to the given schema.
        """
    ),

    (
        "human",
        """
        Analyze the following software requirements
        and generate test cases.

        Requirement document content:

        {requirements}

        Generate comprehensive test cases for these requirements.
        """
    )

])


# --------------------------------
# STEP 6: Create Chain
# --------------------------------

chain = prompt | structured_output


# --------------------------------
# STEP 7: Read DOCX Document
# --------------------------------

def read_docx(file_path):

    loader = Docx2txtLoader(file_path)

    documents = loader.load()

    requirement_text = ""

    for doc in documents:

        requirement_text += doc.page_content + "\n"

    return requirement_text


# --------------------------------
# STEP 8: Generate Test Cases
# --------------------------------

def generate_test_cases(requirements):

    result = chain.invoke({

        "requirements": requirements

    })

    return result


# --------------------------------
# STEP 9: Save Test Cases in Excel
# --------------------------------

def save_to_excel(result):

    test_cases = []

    for testcase in result.test_cases:

        test_cases.append({

            "Test Case ID": testcase.testcase_id,

            "Requirement ID": testcase.requirement_id,

            "Test Scenario": testcase.test_scenario,

            "Test Case Type": testcase.test_case_type,

            "Preconditions": testcase.preconditions,

            "Test Steps": "\n".join(testcase.test_steps),

            "Test Data": testcase.test_data,

            "Expected Result": testcase.expected_result,

            "Priority": testcase.priority

        })

    df = pd.DataFrame(test_cases)

    df.to_excel(
        "Generated_Test_Cases.xlsx",
        index=False
    )

    print("\nExcel file generated successfully!")


# --------------------------------
# STEP 10: Main Execution
# --------------------------------

if __name__ == "__main__":

    file_path = "e-TopUp-VFE_TechnicalProposal_CR_V1.0.docx"

    print("Reading DOCX file...")

    requirements = read_docx(file_path)

    if not requirements.strip():

        raise ValueError("No requirement text found in DOCX file.")

    print("DOCX file loaded successfully!")

    print("\nGenerating test cases using GenAI...")

    result = generate_test_cases(requirements)

    print("\nTotal Test Cases Generated:", len(result.test_cases))

    print("\nSaving test cases to Excel...")

    save_to_excel(result)

    print("\nProject completed successfully!")
