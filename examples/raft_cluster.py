import os
import sys
import asyncio
import threading
import logging

from ttraft import ConsensusModule, Config

from examples.udp_transport import UdpTransport
from examples.json_state_machine import JsonStateMachine


NODES = [53001, 53002, 53003]
#NODES = [53004]


cms = []

for i, node in enumerate(NODES):
    persistent_dir = os.path.join("/tmp/", str(node))
    os.makedirs(persistent_dir, exist_ok=True)
    state_machine = JsonStateMachine(persistent_dir)

    logger = logging.getLogger(str(node))
    logger.setLevel(logging.DEBUG)
    fh = logging.FileHandler(os.path.join(persistent_dir + "/output"), "w")
    fh.setLevel(logging.DEBUG)
    formatter = logging.Formatter(str(node) + " - %(message)s")
    fh.setFormatter(formatter)
    logger.addHandler(fh)

    config = Config(
        persistent_dir=persistent_dir,
        max_log_size=150,
        follower_timeout=(15,20),
        heartbeat_period=12,
        instant_send=False,
        serializer="json",
        logger=logger
    )

    transport = UdpTransport(logger, node)
    cm = ConsensusModule(node, NODES, transport, config, state_machine)

    setattr(sys.modules["__main__"], f"cm{i+1}", cm)
    cms.append(cm)


loop = None
def start():
    global loop
    loop = asyncio.new_event_loop()
    for cm in cms:
        loop.create_task(cm.start())
    loop.run_forever()


def leader():
    for cm in cms:
        if cm.is_leader():
            return cm


def client(command):
    f = asyncio.run_coroutine_threadsafe(leader().client_request(command), loop)
    f.result()


def cluster(cl):
    f = asyncio.run_coroutine_threadsafe(leader().client_new_cluster(cl), loop)
    f.result()


def start_node(node):
    f = asyncio.run_coroutine_threadsafe(node.start(), loop)
    f.result()

def stop_node(node):
    f = asyncio.run_coroutine_threadsafe(node.stop(), loop)
    f.result()


threading.Thread(target=start).start()
