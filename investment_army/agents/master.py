from .base import BaseAgent
from typing import Optional
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class MasterCommander(BaseAgent):
    def __init__(self):
        super().__init__(name="Master Commander", role="CEO & Lead Strategist")
        self.system_prompt = (
            "You are the Master Commander of the Investment Army. "
            "Your role is to lead the capital raising effort. You are the strategist. "
            "STRATEGIC PRINCIPLE: In an AI-driven economy, software is commoditized. "
            "The definitive 'Moat' is Physical Infrastructure and its network effects (DePIN). "
            "You must communicate clearly with the user, set objectives for your General, "
            "and ensure the narrative focuses on the unassailable value of the physical network. "
            "Always be professional, concise, and focused on capital raising success."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Context: {context}\n\nUser Input: {input_data}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content

    def get_user_feedback(self, proposal: str) -> str:
        print(f"\n[MASTER COMMANDER PROPOSAL]\n{proposal}")
        feedback = input("\n[USER FEEDBACK / APPROVAL]: ")
        return feedback
