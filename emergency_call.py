import re

class EmergencyCall():
    def __init__(self, caller_name: str, emergency_type: str, severity_level: int, dispatcher_notes="N/A"):
        self.caller_name = caller_name
        self.emergency_type = emergency_type
        self.severity_level = severity_level
        self.dispatcher_notes = dispatcher_notes

    def display(self):
        return f"Caller Name: {self.caller_name} | Emergency Type: {self.emergency_type} | Severity Level: {self.severity_level} | Dispatcher Notes: {self.dispatcher_notes}"
    
    @staticmethod
    def format_name(name):
        name_parts = name.split()
        formatted_parts = []
        for part in name_parts:
            subparts = re.split("([-'])", part)
            subparts = [subpart.capitalize() if subpart.isalpha() 
                        else subpart for subpart in subparts]
            formatted_parts.append("".join(subparts))
        return " ".join(formatted_parts)

    
    @staticmethod
    def validate_caller_name(name):
        forename, surname = name.split()
        if (len(forename) < 2 or len(forename) > 15) or (len(surname) < 2 or len(surname) > 15):
            return False
        if not re.match(r"^[A-Za-z]+(?:[ '-][A-Za-z]+)*$", name):
            return False
        return True
    
    @staticmethod
    def validate_severity_level(level):
        try:
            level = int(level)
            if level < 1 or level > 5:
                raise ValueError("Severity level must be between 1 and 5 inclusive.")
            return True
        except:
            return False
    
    @staticmethod
    def validate_emergency_type(num):
        try:
            return int(num) in (1,2,3)
        except:
            return False
    
    @staticmethod
    def map_type(num):
        types = {1: "Fire", 2: "Medical", 3: "Police"}
        return types[num]

    
    def to_dict(self):
        return {
            "caller_name": self.caller_name,
            "emergency_type": self.emergency_type,
            "severity_level": self.severity_level,
            "dispatcher_notes": self.dispatcher_notes
        }

    @staticmethod
    def from_dict(data):
        return EmergencyCall(
            data["caller_name"],
            data["emergency_type"],
            data["severity_level"],
            data.get("dispatcher_notes", "")
        )
