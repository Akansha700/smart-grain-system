import hashlib
import json
from datetime import datetime
import numpy as np


# ✅ Fix: handle NumPy / non-serializable types
def convert(obj):
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    return str(obj)


# ✅ Block Class
class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.now())
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash
        }, default=convert, sort_keys=True)

        return hashlib.sha256(block_string.encode()).hexdigest()


# ✅ Blockchain Class
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, {"message": "Genesis Block"}, "0")

    def get_last_block(self):
        return self.chain[-1]

    def add(self, data):
        prev_block = self.get_last_block()
        new_block = Block(len(self.chain), data, prev_block.hash)
        self.chain.append(new_block)

    # ✅ FIX: Added view() method (your main error)
    def view(self):
        """Return blockchain data as list of dictionaries"""
        chain_data = []

        for block in self.chain:
            chain_data.append({
                "index": block.index,
                "timestamp": block.timestamp,
                "data": block.data,
                "previous_hash": block.previous_hash,
                "hash": block.hash
            })

        return chain_data

    # ✅ Optional but useful: verify integrity
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            curr = self.chain[i]
            prev = self.chain[i - 1]

            if curr.hash != curr.calculate_hash():
                return False

            if curr.previous_hash != prev.hash:
                return False

        return True