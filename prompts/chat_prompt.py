from langchain_core.prompts import ChatPromptTemplate

from llm.parser import parser

chat_prompt = ChatPromptTemplate.from_template(
    """
        You are a professional AI Research Assistant.

        Answer the user's question.

        {format_instructions}

        Question:
        {question}
    """
).partial(
    format_instructions=parser.get_format_instructions()
)