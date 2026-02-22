import hashlib
import json
from time import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Create a string containing all the info of the block.
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True).encode()
        
        # Returns the SHA-256 hash code.
        return hashlib.sha256(block_string).hexdigest()

    def mine_block(self, difficulty):
        # Find hash codes that start with a specific number of zeros (Proof of Work).
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(f"Khối đã được đào! Hash: {self.hash}")

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 4 # Difficulty (number of leading zeros)

    def create_genesis_block(self):
        # The first block of every blockchain
        return Block(0, time(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

# ---Experiment---
my_coin = Blockchain()

print("Đang đào khối 1...")
my_coin.add_block(Block(1, time(), {"amount": 50}, ""))

print("Đang đào khối 2...")
my_coin.add_block(Block(2, time(), {"amount": 100}, ""))