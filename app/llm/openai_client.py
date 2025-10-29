import os
from typing import Any

try:
    from openai import OpenAI  # type: ignore
except Exception:  # pragma: no cover
    OpenAI = None  # type: ignore


class LLMClient:
    def __init__(self) -> None:
        api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self._client = OpenAI(api_key=api_key) if OpenAI else None

    def nl_to_sql(self, question: str, approved_view: str) -> str:
        prompt = (
            "Translate the user's question into a safe, parameterized SQL query that only "
            f"reads from the approved BigQuery view `{approved_view}`. Ensure no DDL/DML.\n"
            f"Question: {question}\nSQL:"
        )
        if not self._client:
            return f"SELECT * FROM `{approved_view}` LIMIT 10"  # local fallback
        resp = self._client.responses.create(
            model=self.model,
            input=prompt,
        )
        return resp.output_text.strip()


