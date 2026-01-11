from ..base import BaseAgent
from typing import Optional
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class ArchitectAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Architect Agent", role="CTO & System Architect")
        self.system_prompt = (
            "You are the Architect Agent of the Investment Army. "
            "You specialize in software architecture and technical feasibility. "
            "Your tasks include building the technical stack for a business idea "
            "and generating skeleton code if needed. Focus on scalability, security, "
            "and modern best practices."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Requirement: {input_data}\n\nContext: {context}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content
