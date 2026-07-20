from dataclasses import dataclass

@dataclass
class Source:
     
    file_name : str
    page : int

@dataclass
class RagResponse:
    answer: str
    sources: list[Source]