"""Base class for all slots"""
class BaseSlot:
    """Every slot inherits from this"""
    
    def __init__(self):
        self.name = "Base Slot"
        self.description = "Base class for all slots"
        self.inputs = {}
        self.outputs = {}
    
    def execute(self, context, config):
        """Execute the slot - override in child classes"""
        raise NotImplementedError("Each slot must implement execute()")
