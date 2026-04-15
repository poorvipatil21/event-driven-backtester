import time
import random
from events.event import FillEvent
from utils.event_queue import event_queue


class ExecutionHandler:
    def execute(self, order):
        # simulate latency (5 ms)
        time.sleep(0.005)

        # simulate slippage
        price = 100 + random.uniform(-1, 1)

        event_queue.put(FillEvent(order.symbol, order.quantity, price))