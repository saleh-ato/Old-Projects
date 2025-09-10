from datetime import datetime
from hashlib import sha256
class Transaction():
    def __init__(self, sender, recipient, amount):
        self.timestamp=datetime.now().isoformat()
        self.amount=amount
        self.sender=sender
        self.recipient=recipient
        self.id=sha256((f"{self.timestamp}|{self.sender}|{self.amount}|{self.recipient}").encode()).hexdigest()
trx1=Transaction('saleh','satoshi',5)
print(trx1.id)
print(trx1.timestamp)