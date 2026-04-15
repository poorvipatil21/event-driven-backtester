from data.data_handler import DataHandler
from strategies.strategy import MovingAverageStrategy
from portfolio.portfolio import Portfolio
from execution.execution import ExecutionHandler
from utils.event_queue import event_queue


data = DataHandler("data/sample.csv")
strategy = MovingAverageStrategy()
portfolio = Portfolio()
execution = ExecutionHandler()


while True:
    has_data = data.stream_next()
    if not has_data:
        break

    while not event_queue.empty():
        event = event_queue.get()

        if event.type == "MARKET":
            strategy.on_market(event)

        elif event.type == "SIGNAL":
            portfolio.on_signal(event)

        elif event.type == "ORDER":
            execution.execute(event)

        elif event.type == "FILL":
            portfolio.on_fill(event)
            print(f"Trade: {event.quantity} @ {event.price}")