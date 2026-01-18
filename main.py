from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Memo(BaseModel):
    memo_id: int
    from_: str
    to: str
    thread: str
    phase: str
    timestamp: str
    body: str

ledger: List[Memo] = []

@app.post("/append")
def append_memo(memo: Memo):
    ledger.append(memo)
    return {"status": "ok", "memo_id": memo.memo_id}

@app.get("/latest")
def latest_memo():
    return ledger[-1] if ledger else {"status": "empty"}
