from events.event import SignalEvent
from utils.event_queue import event_queue


class MovingAverageStrategy:
    def __init__(self):
        self.prices = []

    def on_market(self, event):
        price = event.data['close']
        self.prices.append(price)

        if len(self.prices) < 20:
            return

        short_ma = sum(self.prices[-5:]) / 5
        long_ma = sum(self.prices[-20:]) / 20

        if short_ma > long_ma:
            event_queue.put(SignalEvent("AAPL", "BUY"))
        elif short_ma < long_ma:
            event_queue.put(SignalEvent("AAPL", "SELL"))