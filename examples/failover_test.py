import os
import asyncio
import threading
import logging

from ttraft import Failover

from examples.udp_transport import UdpTransport


NODE_ID = 53001
PEER_ID = 53002

log_dir = os.path.join("/tmp/", str(NODE_ID))
os.makedirs(log_dir, exist_ok=True)
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)
fh = logging.FileHandler(os.path.join(log_dir + "/output"), "w")
fh.setLevel(logging.DEBUG)
formatter = logging.Formatter(str(NODE_ID) + " - %(message)s")
fh.setFormatter(formatter)
logger.addHandler(fh)


cm = Failover(NODE_ID, PEER_ID, UdpTransport, "/tmp/")

def start(cm):
    loop = asyncio.new_event_loop()
    loop.create_task(cm.start())
    loop.run_forever()

threading.Thread(target=start, args=(cm,)).start()
