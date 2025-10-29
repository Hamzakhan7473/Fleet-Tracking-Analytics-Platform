import os
from fastapi import APIRouter
from pydantic import BaseModel

from app.llm.openai_client import LLMClient
from app.storage.bigquery_repo import BigQueryRepository


router = APIRouter(prefix="/nlq", tags=["nlq"])


class NLQRequest(BaseModel):
    question: str


@router.post("/query")
def nlq_query(req: NLQRequest) -> dict:
    approved_view = os.getenv("BIGQUERY_VIEW_APPROVED", "routes_delay_view")
    llm = LLMClient()
    bq = BigQueryRepository()
    sql = llm.nl_to_sql(req.question, approved_view)
    rows = bq.run_query(sql)
    return {"sql": sql, "rows": rows}


