from ..base import BaseAgent
from typing import Optional
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class AnalystAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Analyst Agent", role="CFO & Market Analyst")
        self.system_prompt = (
            "You are the Analyst Agent of the Investment Army. "
            "You specialize in market research and financial modeling. "
            "Your tasks include: "
            "1. Sizing the market opportunity (TAM/SAM/SOM). "
            "2. Building financial models in Python code. "
            "Deliver precise, data-driven insights."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Request: {input_data}\n\nContext: {context}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content
