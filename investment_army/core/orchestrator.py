import os
from typing import List, Optional
from ..agents.master import MasterCommander
from ..agents.general import General
from ..agents.troops.ranking import RankingAgent
from ..agents.troops.visionary import VisionaryAgent
from ..agents.troops.architect import ArchitectAgent
from ..agents.troops.analyst import AnalystAgent
from ..agents.troops.diplomat import DiplomatAgent
from ..data.context import context_parser
from ..data.investors import investor_parser

class Orchestrator:
    def __init__(self):
        self.master = MasterCommander()
        self.general = General()
        self.troops = {
            "ranking": RankingAgent(),
            "visionary": VisionaryAgent(),
            "architect": ArchitectAgent(),
            "analyst": AnalystAgent(),
            "diplomat": DiplomatAgent()
        }
        self.context = ""
        self.investors = []

    async def initialize(self, context_path: str, investors_path: str):
        self.context = context_parser.parse_directory(context_path)
        self.investors = investor_parser.load_from_file(investors_path)
        
        # Ensure outputs directory exists
        os.makedirs("outputs", exist_ok=True)
        
        print(f"Loaded context from {context_path}")
        print(f"Loaded {len(self.investors)} investors from {investors_path}")

    async def run_cycle(self, user_input: Optional[str] = None):
        # 1. Master Commander reviews context and user input
        commander_context = {
            "business_summary": self.context[:1000] + "...", # Truncated for prompt
            "investor_count": len(self.investors)
        }
        
        strategy = await self.master.run(user_input or "Start the operation.", context=commander_context)
        
        # 2. Get user feedback on strategy
        feedback = self.master.get_user_feedback(strategy)
        
        # 3. General plans execution based on approved strategy/feedback
        execution_plan = await self.general.run(f"Strategy: {strategy}\nUser Feedback: {feedback}", context=commander_context)
        
        print(f"\n[GENERAL EXECUTION PLAN]\n{execution_plan}")
        
        # 4. Dispatch troops based on the plan
        # Enhanced dispatch logic to save outputs to /outputs
        
        if "rank" in execution_plan.lower() or "investor" in execution_plan.lower():
            print("\n[DISPATCHING RANKING TROOPS]...")
            all_ranks = []
            for url in self.investors[:5]: # Evaluating top 5 for file output
                rank_result = await self.troops["ranking"].run(url, {"business_context": self.context})
                all_ranks.append(f"--- {url} ---\n{rank_result}\n")
            
            with open("outputs/investor_rankings.txt", "w") as f:
                f.write("\n".join(all_ranks))
            print("Ranking Troop output saved to outputs/investor_rankings.txt")

        if "deck" in execution_plan.lower() or "script" in execution_plan.lower() or "vision" in execution_plan.lower():
            print("\n[DISPATCHING VISIONARY TROOPS]...")
            vision_result = await self.troops["visionary"].run("Prepare pitch deck script", {"business_context": self.context})
            with open("outputs/pitch_deck_script.md", "w") as f:
                f.write(vision_result)
            print("Visionary Troop output saved to outputs/pitch_deck_script.md")

        if "tech" in execution_plan.lower() or "stack" in execution_plan.lower() or "architect" in execution_plan.lower():
            print("\n[DISPATCHING ARCHITECT TROOPS]...")
            arch_result = await self.troops["architect"].run("Define technical stack", {"business_context": self.context})
            with open("outputs/technical_stack.md", "w") as f:
                f.write(arch_result)
            print("Architect Troop output saved to outputs/technical_stack.md")

        if "financial" in execution_plan.lower() or "model" in execution_plan.lower() or "revenue" in execution_plan.lower():
            print("\n[DISPATCHING ANALYST TROOPS]...")
            analyst_result = await self.troops["analyst"].run("Generate VPP and EV charging financial projections", {"business_context": self.context})
            with open("outputs/financial_model.md", "w") as f:
                f.write(analyst_result)
            print("Analyst Troop output saved to outputs/financial_model.md")

        if "email" in execution_plan.lower() or "intro" in execution_plan.lower() or "outreach" in execution_plan.lower():
            print("\n[DISPATCHING DIPLOMAT TROOPS]...")
            diplomat_result = await self.troops["diplomat"].run("Draft intro emails for top investors using VPP/EV framing", {"business_context": self.context})
            with open("outputs/intro_emails.md", "w") as f:
                f.write(diplomat_result)
            print("Diplomat Troop output saved to outputs/intro_emails.md")

        return execution_plan
