from app.llm.base import LLMClient


class AzureOpenAIClient(LLMClient):

    async def complete(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError(
            "Azure OpenAI integration not implemented yet."
        )