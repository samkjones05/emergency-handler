from emergency_call import EmergencyCall

class EmergencyQueue:

    all_queues = {}

    def __init__(self, passhashed, max_size=20):
        self.calls = []
        self.max_size = max_size
        self.size = 0
        self.passhashed = passhashed
        EmergencyQueue.all_queues[id(self)] = self
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.max_size
    
    def peek(self):
        if self.is_empty():
            return "Emergency queue empty. Please add some calls and try again later."
        return "First due call peeked:\n" + self.calls[0].display()
    
    def enqueue(self, call: EmergencyCall):
        self.calls.append(call)
        self.size += 1
    
    def dequeue(self):
        if self.is_empty():
            return "Emergency queue empty. Please add some calls and try again later."
        self.size -= 1
        return f"Call removed:\n{self.calls.pop(0).display()}\n"
    
    def retrieve_by_type(self, type):
        return f"All calls with emergency type '{type}:'\n" + "\n".join(call.display() for call in self.calls if call.emergency_type == type)
    
    def sorted_calls(self):
        sorted_calls = sorted(self.calls, key=lambda call: (call.severity_level, call.caller_name))
        return f"All calls sorted (by severity level and caller name):\n" + "\n".join(call.display() for call in sorted_calls)
        
    
    def to_string(self):
        return "All calls queued:\n" + "\n".join(call.display() for call in self.calls)
    
    def to_dict(self):
        return {
            "password_hash": self.passhashed.decode('utf-8'),
            "max_size": self.max_size,
            "calls": [call.to_dict() for call in self.calls]
        }

    @staticmethod
    def from_dict(data):
        eq = EmergencyQueue(data["password_hash"].encode('utf-8'), data["max_size"])
        eq.calls = [EmergencyCall.from_dict(c) for c in data["calls"]]
        eq.size = len(eq.calls)
        return eq

    

    

