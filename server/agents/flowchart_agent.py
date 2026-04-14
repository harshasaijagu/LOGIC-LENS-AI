import json
import re

from core.prompt_library import FLOWCHART_SYSTEM_PROMPT
from llm.base import BaseLLM


class FlowchartAgent:
    def __init__(self, llm: BaseLLM):
        self.llm = llm

    def _extract_mermaid_from_response(self, response: str) -> str:
        try:
            parsed = json.loads(response)
            return parsed["mermaid"]
        except (json.JSONDecodeError, KeyError, TypeError):
            # Fallback: try to extract a JSON object from mixed model output.
            match = re.search(r"\{[\s\S]*\}", response)
            if match:
                parsed = json.loads(match.group(0))
                return parsed["mermaid"]
            raise ValueError("Unable to parse Mermaid JSON from model response.")

    def get_result(self, summary: str) -> str:
        response = self.llm.get_result(FLOWCHART_SYSTEM_PROMPT, summary)
        return self._extract_mermaid_from_response(response)
