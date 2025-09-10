import json
import random
from datetime import datetime
from hashlib import sha256
from time import sleep
import time
from config import MINE_RATE,SECONDS
import threading

Default_Difficulty=3
class Blockchain(object):
    height=1
    pending_transactions = []
    def __init__(self):
        self.chain = []
        """Create the genesis block"""
        self.genesis_block_creator()
        self.proof_of_work()

    def genesis_block_creator(self):
        genesis_block=Block(index=self.height,timestamp=datetime.utcnow().isoformat(), transactions=["Never gonna give you up/Never gonna let you down"],previous_hash="")
        genesis_block.nonce="First Block Nonce"
        block_hash=Block.hash(genesis_block)
        # block_hash="0000000"
        while not network_difficulty(block_hash,4):
            genesis_block.timestamp=datetime.utcnow().isoformat()
            genesis_block.previous_hash=block_hash
            block_hash=Block.hash(genesis_block)
        print("Created Genesis Block!")
        genesis_block.hash=block_hash
        print("block:",genesis_block.__dict__)
        self.chain.append(genesis_block)
        return genesis_block

    def last_block(self):
        # Returns the last block in the chain (if there are blocks)
        return self.chain[-1] if self.chain else None
    # @property
    # def last_block(self):
    #     return self.chain[-1] if self.chain else None
    def new_block(self, previous_hash=None):
        if len(self.chain)!=0 and previous_hash==None:
            return "Error! Previous hash is not available!"
        block=Block(len(self.chain),datetime.utcnow().isoformat(),self.pending_transactions,previous_hash)
        block_hash = Block.hash(block)
        block.hash = block_hash
        self.pending_transactions = []
        self.chain.append(block)
        print(f"Created block {block.index}")
        return block
    def proof_of_work(self):

        # network_difficulty((Block.hash(block)),3)
        pass
    def new_transaction(self, sender:str, recipient:str, amount:int):
        self.pending_transactions.append(Transaction(sender,recipient,amount))
        return self.last_block().index + 1
    def add_block(self, block, previous_hash):
        if len(self.chain)!=0 and previous_hash==None and Block.hash(self.last_block())==None:
            return "Error! Previous hash is not available!"
        previous_hash=Block.hash(self.last_block())
        block.previous_hash=previous_hash
        block.transactions+=self.pending_transactions
        self.pending_transactions = []
        self.chain.append(block)
        print(f"Created block {block.index}")
        return block
class Block():
    # hash=None
    nonce=None
    def __init__(self, index=None, timestamp=datetime.utcnow().isoformat(), transactions=[], previous_hash=""):
        self.index=index
        self.timestamp=timestamp
        self.transactions=transactions
        self.previous_hash=previous_hash
    @staticmethod
    def hash(block):
        block_string = json.dumps(str(block.__dict__), sort_keys=True).encode()
        return sha256(block_string).hexdigest()

def mine_block(difficulty=Default_Difficulty or 3):
    global blockchain
    block = Block()
    block.index=blockchain.height
    block.transactions=blockchain.pending_transactions
    block.previous_hash=blockchain.last_block().hash
    while True:
        block.timestamp=timestamp=datetime.utcnow().isoformat
        block.nonce=format(random.getrandbits(64), "x")
        block.hash=Block.hash(block)
        if network_difficulty(block.hash,difficulty):
            break
    blockchain.chain.append(block)
    blockchain.height+=1
    return "mined a block! block index:\n>",block.index

def network_difficulty(string,n):
    if string[:n]=="0"*n:
        return True
    else:
        return False

# def avg_block_rate():
    # global Default_Difficulty
    # import time
    # times = []
    # average_time=0
    # while True:
    #     start_time = (time.time_ns()/SECONDS)
    #     mine_block(difficulty=Default_Difficulty)
    #     end_time = (time.time_ns()/SECONDS)
    #     try:
    #         time_to_mine = end_time-start_time
    #         times.append(time_to_mine)
    #         average_time = sum(times) / len(times)
    #     except:
    #         time_to_mine=0
    #     if MINE_RATE<time_to_mine:
    #         Default_Difficulty-=1
    #     elif MINE_RATE>time_to_mine:
    #         Default_Difficulty+=1
    #     print(f'New Block Difficulty is: {Default_Difficulty}')
    #     print(f'Time to mine new block: {time_to_mine}s')
    #     print(f'Average time to add blocks: {average_time}s\n')

class Transaction():
    def __init__(self, sender:str, recipient:str, amount:int) -> None:
        self.sender=sender
        self.recipient=recipient
        self.amount=amount

class Block_Manager():
    global blockchain
    def block_creator(self):
        block_time=int(time.perf_counter())
        time_diff=0
        while True:
            # print(len(blockchain.pending_transactions))
            if (int(time_diff)==4) or len(blockchain.pending_transactions)==10000:
                # block is full
                print("block created: ",mine_block())
                if blockchain.height%3==0:
                    print(blockchain.last_block().hash)
                block_time=int(time.perf_counter())
            time_diff=int(time.perf_counter()) - block_time
            print(len(blockchain.last_block().transactions))
def set_interval(func, sec):
    def func_wrapper():
        set_interval(func, sec)
        func()
    t = threading.Timer(sec, func_wrapper)
    t.start()
    return t

def main():
    print("main()\n--------")
    global blockchain
    blockchain = Blockchain()
    # tr1=blockchain.new_transaction("0x48sa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",558)
    # tr2=blockchain.pending_transactions.append(Transaction("0xsalesa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",558))
    for i in range(10000):
        blockchain.pending_transactions.append(Transaction("0xsalesa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",random.randrange(0,10)))
    # print(mine_block())
    # mine_block()
    # print(blockchain.last_block().__dict__)
    block_manager=Block_Manager()
    th1 = threading.Thread(target=block_manager.block_creator, args=())
    th1.start()
    # th2 = threading.Thread(target=, args=())#socket
    th2 = threading.Thread(target=print, args=("thread 2"))#socket
    # th1.join()
    th2.start()
    th3 = threading.Thread(target=print, args=(blockchain.last_block().transactions))#socket
    # th1.join()
    th3.start()
    # print()
    # block_manager.block_creator()
    # th1 = threading.Thread(target=set_interval, args=(block_manager.block_creator,1,))  
    # th2 = threading.Thread(target=set_interval, args=())  
    # th1.start()
    # th2.start()
    # th1.join()
    # th2.join()
    # print(blockchain.last_block().__dict__)
    # print(blockchain.last_block().transactions[0].__dict__)
    # print(blockchain.last_block().transactions[-1].__dict__)

if __name__=="__main__":
    main()