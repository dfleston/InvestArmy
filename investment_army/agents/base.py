from abc import ABC, abstractmethod
from typing import List, Optional, Union
import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import BaseMessage

load_dotenv()

class BaseAgent(ABC):
    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        self.provider = os.getenv("LLM_PROVIDER", "anthropic").lower()
        self.model_name = os.getenv("MODEL_NAME")
        
        if self.provider == "anthropic":
            self.llm = ChatAnthropic(
                model=self.model_name or "claude-3-sonnet-20240229",
                temperature=0.7,
                anthropic_api_key=os.getenv("ANTHROPIC_API_KEY")
            )
        elif self.provider == "google-genai":
            self.llm = ChatGoogleGenerativeAI(
                model=self.model_name or "gemini-1.5-pro",
                temperature=0.7,
                google_api_key=os.getenv("GOOGLE_API_KEY")
            )
        else:
            raise ValueError(f"Unsupported LLM_PROVIDER: {self.provider}. Use 'anthropic' or 'google-genai'.")
    
    @abstractmethod
    async def run(self, input_data: str, context: Optional[dict] = None) -> str:
        pass

    def _get_chat_history_str(self, messages: List[BaseMessage]) -> str:
        return "\n".join([f"{m.type}: {m.content}" for m in messages])
