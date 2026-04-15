from events.event import OrderEvent
from utils.event_queue import event_queue


class Portfolio:
    def __init__(self):
        self.position = 0
        self.cash = 100000
        self.equity = 100000
        self.max_equity = 100000

    def on_signal(self, signal):
        if signal.signal_type == "BUY":
            event_queue.put(OrderEvent(signal.symbol, "MKT", 10))
        elif signal.signal_type == "SELL":
            event_queue.put(OrderEvent(signal.symbol, "MKT", -10))

    def on_fill(self, fill):
        self.position += fill.quantity
        self.cash -= fill.quantity * fill.price
        self.equity = self.cash + self.position * fill.price

        # drawdown check
        self.max_equity = max(self.max_equity, self.equity)
        drawdown = (self.max_equity - self.equity) / self.max_equity

        if drawdown > 0.2:
            print("⚠️ Max drawdown hit. Stopping.")
            exit()