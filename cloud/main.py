"""
Backend Cloud: recebe dados do Fog via REST API, armazena e expõe endpoint de consulta
"""

from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import uvicorn
import jwt


SECRET_KEY = "iotresilientsecret"
ALGORITHM = "HS256"
security = HTTPBearer()
data_store = []


app = FastAPI(title="IoT Resilient Cloud API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def verify_jwt(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido")

@app.post("/api/data")
async def receive_data(request: Request, user=Depends(verify_jwt)):
    data = await request.json()
    data_store.append(data)
    return {"status": "received"}



@app.get("/api/data")
async def get_data(user=Depends(verify_jwt)):
    return JSONResponse(content=data_store)

# Alerta inteligente: retorna alerta se temperatura média > 70

@app.get("/api/alert")
async def get_alert(user=Depends(verify_jwt)):
    temps = [d["temperature"] for d in data_store if "temperature" in d]
    if temps:
        avg = sum(temps) / len(temps)
        if avg > 70:
            return {"alert": True, "message": "Risco de sobrecarga térmica!", "avg_temp": avg}
        else:
            return {"alert": False, "avg_temp": avg}
    return {"alert": False, "message": "Sem dados."}



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
