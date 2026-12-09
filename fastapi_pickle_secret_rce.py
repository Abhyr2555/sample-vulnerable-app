import base64
import importlib
import pickle
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. CRITICAL: Hardcoded JWT Master Secret & AWS Credentials (Triggers Secret Scanning)
JWT_MASTER_SECRET = "prod-fastapi-jwt-signing-secret-key-2026!"
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


class TaskRequest(BaseModel):
    module_name: str
    func_name: str
    arg: str


# 2. CRITICAL: Remote Code Execution (RCE) via Insecure Pickle Deserialization
@app.post("/api/v1/session/restore")
def restore_session(session_blob: str = Header(...)):
    try:
        raw_bytes = base64.b64decode(session_blob)
        # Arbitrary code execution when untrusted base64 pickle payload is decoded
        user_session = pickle.loads(raw_bytes)
        return {"status": "restored", "session": str(user_session)}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


# 3. CRITICAL: Arbitrary Code Execution via Dynamic Module Import & Execution
@app.post("/api/v1/admin/run-task")
def run_dynamic_task(req: TaskRequest):
    mod = importlib.import_module(req.module_name)
    fn = getattr(mod, req.func_name)
    return {"output": str(fn(req.arg))}
