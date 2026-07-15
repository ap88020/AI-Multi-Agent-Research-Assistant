from langchain_core.output_parsers import PydanticOutputParser

from llm.schemas import ResearchResponse

parser = PydanticOutputParser(
    pydantic_object= ResearchResponse
)