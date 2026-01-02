import asyncio

from ttraft.transport import TransportInterface


class UdpProtocol(asyncio.DatagramProtocol):
    def __init__(self, logger, recv_callback):
        self.logger = logger
        self.recv_callback = recv_callback

    def connection_made(self, transport):
        pass
        #self.transport = transport

    def datagram_received(self, data, sender):
        self.recv_callback(data, sender)

    def error_received(self, exc):
        self.logger.error(f"UPD error received {exc}")

    def connection_lost(self, exc):
        self.logger.error(f"UDP connection lost {exc}")


class UdpTransport(TransportInterface):
    def __init__(self, logger, port):
        self.logger = logger
        self.port = port
        self.protocol = UdpProtocol(self.logger, self.recv_callback)
        self.recv_queue = asyncio.Queue()

    def recv_callback(self, data, sender):
        self.recv_queue.put_nowait((data, sender[1]))

    async def recv(self):
        return await self.recv_queue.get()

    async def send(self, data, dst):
        self.transport.sendto(data, ("localhost", dst))

    async def start(self):
        loop = asyncio.get_running_loop()
        self.transport, _ = await loop.create_datagram_endpoint(
                lambda: self.protocol, ("localhost", self.port))

    async def stop(self):
        if self.transport is not None:
            self.transport.close()
