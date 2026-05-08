from app.llm.base import LLMClient


class LocalLLMClient(LLMClient):

    async def complete(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:
        raise NotImplementedError(
            "Local LLM integration not implemented yet."
        )