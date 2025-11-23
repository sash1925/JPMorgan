class TradingService:
    def __init__(self):
        self.balance = 0
        self.ledger = []
        self.holdings = {}

    def deposit(self, amount):
        self.balance += amount
        self.ledger.append({"type": "deposit", "amount": amount})
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.ledger.append({"type": "withdraw", "amount": amount})
        return self.balance

    def buy(self, symbol, qty, price):
        cost = qty * price
        if cost > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= cost
        self.holdings[symbol] = self.holdings.get(symbol, 0) + qty
        self.ledger.append({"type": "buy", "symbol": symbol, "qty": qty, "price": price})
        return self.holdings

    def sell(self, symbol, qty, price):
        if self.holdings.get(symbol, 0) < qty:
            raise ValueError("Not enough quantity")
        self.holdings[symbol] -= qty
        revenue = qty * price
        self.balance += revenue
        self.ledger.append({"type": "sell", "symbol": symbol, "qty": qty, "price": price})
        return self.holdings


    def pnl(self, symbol, current_price):
        qty = self.holdings.get(symbol, 0)
        if qty == 0:
            return 0

        # Calculate total cost of **current** holdings
        total_cost = sum(
            e["qty"] * e["price"]
            for e in self.ledger
            if e.get("type") == "buy" and e.get("symbol") == symbol
        )

        # Calculate cost of sold shares
        sold_qty = sum(
            e["qty"]
            for e in self.ledger
            if e.get("type") == "sell" and e.get("symbol") == symbol
        )

        # Adjust total cost: remove cost of sold shares
        avg_buy_price = total_cost / (qty + sold_qty)
        remaining_cost = avg_buy_price * qty

        # Current value of remaining shares
        current_value = qty * current_price

        return current_value - remaining_cost
