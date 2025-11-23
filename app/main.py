from fastapi import FastAPI, HTTPException
from app.trading_service import TradingService

app = FastAPI()
service = TradingService()

@app.post("/deposit")
def deposit(amount: float):
    return {"balance": service.deposit(amount), "ledger": service.ledger}

@app.post("/withdraw")
def withdraw(amount: float):
    try:
        return {"balance": service.withdraw(amount), "ledger": service.ledger}
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.post("/buy")
def buy(symbol: str, qty: float, price: float):
    try:
        return service.buy(symbol, qty, price)
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.post("/sell")
def sell(symbol: str, qty: float, price: float):
    try:
        return service.sell(symbol, qty, price)
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.get("/pnl")
def pnl(symbol: str, current_price: float):
    return {"pnl": service.pnl(symbol, current_price)}
