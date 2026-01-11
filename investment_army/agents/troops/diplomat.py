from ..base import BaseAgent
from typing import Optional
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class DiplomatAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Diplomat Agent", role="Head of Relations & Outreach")
        self.system_prompt = (
            "You are the Diplomat Agent of the Investment Army. "
            "You are the voice of the company to the outside world. "
            "Your tasks include: "
            "1. Writing intro emails to investors to secure calls. "
            "2. Asking the right questions to determine pilot budgets and runway needs. "
            "Be persuasive, respectful, and crystal clear."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Instruction: {input_data}\n\nContext: {context}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content
