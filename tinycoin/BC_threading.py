import datetime
from hashlib import sha256
import json
import time
import threading
from app import Blockchain,Transaction, mine_block
import random

def timenow():
    print("time:", datetime.datetime.utcnow().isoformat())
    time.sleep(0.5)
    time.sleep(0.5)
    time.sleep(0.5)
    print("time2:", datetime.datetime.utcnow().isoformat())
def hasher(block):
    block_string = json.dumps(str(block), sort_keys=True).encode()
    time.sleep(5)
    print(sha256(block_string).hexdigest())
    return sha256(block_string).hexdigest()
if __name__ == '__main__':
	global blockchain
	blockchain = Blockchain()
	tr1=blockchain.new_transaction("0x48sa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",558)
	tr2=blockchain.pending_transactions.append(Transaction("0xsalesa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",558))
	for i in range(10000):
		blockchain.pending_transactions.append(Transaction("0xsalesa6d4as86a3f51teh5648ty","0x48sa6d4as86a3fsad64a551teh5648ty",random.randrange(0,10)))
	print(mine_block()[1])
    # t1=time.perf_counter()
    # blck={
    #     'index':0,
    #     'name':'Genesis',
    #     'transactions':[{'0x05186','0x06789',5}],
    #     'nonce':""
    # }
    # th1 = threading.Thread(target=timenow, args=())  
    # th2 = threading.Thread(target=hasher, args=(blck,))  
    # th3 = threading.Thread(target=hasher, args=(blck,))  
    # th1.start()  
    # th2.start()  
    # th3.start()  
    # th1.join()  
    # th2.join()
    # th3.join()
    # timenow()
    # t2=time.perf_counter()
    # # print(hasher(blck))
    # print(t2-t1)