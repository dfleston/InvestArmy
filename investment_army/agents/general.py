from .base import BaseAgent
from typing import Optional, List
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class General(BaseAgent):
    def __init__(self):
        super().__init__(name="General", role="Operations Orchestrator")
        self.system_prompt = (
            "You are the General of the Investment Army. "
            "You report to the Master Commander. Your role is to orchestrate the troops "
            "to execute the strategy. You break down high-level goals into specific tasks "
            "for specialized agents (Ranking, Visionary, Architect, Analyst, Diplomat). "
            "You prioritize efficiency and clear execution paths."
        )

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Master Commander Instructions: {input_data}\n\nBusiness Context: {context}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content

    def plan_execution(self, objective: str) -> List[str]:
        # Implementation for task decomposition will go here
        pass
