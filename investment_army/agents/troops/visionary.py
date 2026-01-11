from ..base import BaseAgent
from typing import Optional
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class VisionaryAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Visionary Agent", role="Creative Director")
        self.system_prompt = (
            "You are the Visionary Agent. Your role is to craft high-impact narratives and scripts. "
            "STRATEGIC THEME: Focus on 'Infrastructure as the Real Moat.' "
            "In a world where AI makes software a commodity, the physical deployment of "
            "Virtual Power Plants and Mesh Networks creates an unassailable network effect. "
            "Always frame the business as a leader in DePIN (Decentralized Physical Infrastructure Networks)."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Instruction: {input_data}\n\nContext: {context}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content
