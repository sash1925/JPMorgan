from app.trading_service import TradingService

def test_deposit():
    t = TradingService()
    assert t.deposit(100) == 100

def test_withdraw():
    t = TradingService()
    t.deposit(200)
    assert t.withdraw(50) == 150

def test_buy_sell_and_pnl():
    t = TradingService()
    t.deposit(500)
    t.buy("AAPL", 2, 100)
    t.sell("AAPL", 1, 150)
    assert t.holdings["AAPL"] == 1
    assert t.pnl("AAPL", 150) == 50
