import os
import sys
import asyncio
import logging

from ttraft import Failover

from udp_transport import UdpTransport


async def main():
    log_dir = os.path.join("/tmp/", sys.argv[1])
    os.makedirs(log_dir, exist_ok=True)
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    fh = logging.FileHandler(os.path.join(log_dir + "/output"), "w")
    fh.setLevel(logging.DEBUG)
    sh = logging.StreamHandler()
    sh.setLevel(logging.DEBUG)
    formatter = logging.Formatter(sys.argv[1] + " - %(message)s")
    fh.setFormatter(formatter)
    sh.setFormatter(formatter)
    logger.addHandler(fh)
    logger.addHandler(sh)

    node_id = int(sys.argv[1])
    peer_id = int(sys.argv[2])

    fo = Failover(node_id, peer_id, UdpTransport, "/tmp/")
    await fo.start()

    loop = asyncio.get_running_loop()
    f = loop.create_future()
    await f


if __name__ == "__main__":
    asyncio.run(main())
