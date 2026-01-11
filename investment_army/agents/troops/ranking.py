from ..base import BaseAgent
from typing import Optional, List
import requests
from bs4 import BeautifulSoup
from langchain.prompts import ChatPromptTemplate
from langchain.schema.messages import HumanMessage, SystemMessage

class RankingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="Ranking Agent", role="Investor Scout")
        self.system_prompt = (
            "You are the Ranking Agent of the Investment Army. "
            "Your job is to analyze an investor's website content and determine if they are a good fit "
            "for the given business context. Rank them on a scale of 1-10.\n\n"
            "STRATEGIC INSIGHT: In the current AI-driven era, software is often a commodity. "
            "The real moat is physical infrastructure and the network effects of deployed hardware. "
            "Prioritize investors who understand that 'Physical Infrastructure Network Effects' (DePIN) "
            "trumps high-growth software-only plays. Provide a brief rationale."
        )

    async def analyze_investor(self, url: str, business_context: str) -> str:
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            text = soup.get_text(separator=' ', strip=True)[:3000] # Get first 3000 chars
        except Exception as e:
            text = f"Error scraping {url}: {e}"

        prompt = ChatPromptTemplate.from_messages([
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=f"Business Context: {business_context}\n\nInvestor Site Content from {url}:\n{text}")
        ])
        
        response = await self.llm.ainvoke(prompt.format_messages())
        return response.content

    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        # Expected input_data is the URL
        return await self.analyze_investor(input_data, context.get("business_context", ""))
