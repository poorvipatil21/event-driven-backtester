import pandas as pd
from events.event import MarketEvent
from utils.event_queue import event_queue


class DataHandler:
    def __init__(self, filepath):
        self.data = pd.read_csv(filepath)
        self.pointer = 0

    def stream_next(self):
        if self.pointer < len(self.data):
            row = self.data.iloc[self.pointer]
            event_queue.put(MarketEvent(row))
            self.pointer += 1
            return True
        return False