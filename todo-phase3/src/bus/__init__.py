from collections import defaultdict
from inspect import isclass

class EventBus:
    def __init__(self):
        self.subscribers = defaultdict(list)

    def subscribe(self, event_type, handler):
        self.subscribers[event_type].append(handler)

    def publish(self, event):
        # Publish to handlers subscribed to the exact event type
        event_type = type(event)
        if event_type in self.subscribers:
            for handler in self.subscribers[event_type]:
                handler(event)

        # Publish to handlers subscribed to base event types (inheritance)
        for subscribed_event_type, handlers in self.subscribers.items():
            if isclass(subscribed_event_type) and issubclass(event_type, subscribed_event_type):
                if subscribed_event_type != event_type: # Avoid double publishing to exact type
                    for handler in handlers:
                        handler(event)