from llm.mistral import get_llm
from prompts.chat_prompt import chat_prompt
from llm.parser import parser


llm = get_llm()


chain = chat_prompt | llm | parser

def chat(question:str) -> str:
    return chain.invoke(
        {
            "question":question
        }
    )

