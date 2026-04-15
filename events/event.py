class Event:
    pass


class MarketEvent(Event):
    def __init__(self, data):
        self.type = "MARKET"
        self.data = data


class SignalEvent(Event):
    def __init__(self, symbol, signal_type):
        self.type = "SIGNAL"
        self.symbol = symbol
        self.signal_type = signal_type


class OrderEvent(Event):
    def __init__(self, symbol, order_type, quantity):
        self.type = "ORDER"
        self.symbol = symbol
        self.order_type = order_type
        self.quantity = quantity


class FillEvent(Event):
    def __init__(self, symbol, quantity, price):
        self.type = "FILL"
        self.symbol = symbol
        self.quantity = quantity
        self.price = price