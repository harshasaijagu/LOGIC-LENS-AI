from typing import Dict, List

from openai import OpenAI

from llm.base import BaseLLM

MODEL_MAP = {
    "llama2-70b": "meta-llama/Llama-2-70b-chat-hf",
    "llama3-70b": "meta-llama/Llama-3-70b-chat-hf",
}


class TogetherAILLM(BaseLLM):
    def __init__(self, name: str, api_key: str):
        super().__init__(name)
        if name not in MODEL_MAP:
            raise ValueError(f"Unsupported Together model alias: {name}")
        self.client = OpenAI(api_key=api_key, base_url="https://api.together.xyz/v1")
        self.model_name = MODEL_MAP[name]

    def get_result(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.choices[0].message.content or ""

    def get_result_with_history(
        self, system_prompt: str, chat_history: List[Dict[str, str]]
    ) -> str:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "system", "content": system_prompt}] + chat_history,
        )
        return response.choices[0].message.content or ""
