from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

class RiskService:
    def __init__(self, llm):
        self.chain = RunnableSequence(
            PromptTemplate.from_template(
                """
                You are a legal risk analysis assistant.

                Clause:
                {clause}

                Identify:
                - Risk level (High/Medium/Low)
                - Reason
                """
            ),
            llm,
            StrOutputParser()
        )

    def analyze_clause(self, clause_text: str) -> str:
        return self.chain.invoke({"clause": clause_text})
