import os
import sys
import asyncio
import logging

from ttraft import ConsensusModule, Config

from udp_transport import UdpTransport


async def main():
    node = int(sys.argv[1])
    cluster = [node]
    for peer in sys.argv[2:]:
        cluster.append(int(peer))

    persistent_dir = os.path.join("/tmp/", str(node))
    os.makedirs(persistent_dir, exist_ok=True)
    logger = logging.getLogger(str(node))
    logger.setLevel(logging.DEBUG)
    fh = logging.FileHandler(os.path.join(persistent_dir + "/output"), "w")
    fh.setLevel(logging.DEBUG)
    sh = logging.StreamHandler()
    sh.setLevel(logging.DEBUG)
    formatter = logging.Formatter(str(node) + " - %(message)s")
    fh.setFormatter(formatter)
    sh.setFormatter(formatter)
    logger.addHandler(fh)
    logger.addHandler(sh)

    config = Config(persistent_dir=persistent_dir, max_log_size=1500,
        serializer="json", logger=logger)
    transport = UdpTransport(logger, node)
    cm = ConsensusModule(node, cluster, transport, config)

    await cm.start()

    loop = asyncio.get_running_loop()
    f = loop.create_future()
    await f


if __name__ == "__main__":
    asyncio.run(main())
