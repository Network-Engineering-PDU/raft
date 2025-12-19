# Raft consensus algorithm

Raft implementation with an abstract transport layer. The raft paper can be
found [here](https://raft.github.io/raft.pdf).


## Examples
Both examples use an UPD transport layer running locally. The nodes are
identified by their UDP port. The first one, *main.py*, runs a Raft node,
printing the log in the terminal.

	$ python examples/main.py NODE_ID [PEER_ID PEER_ID ...]

The second example is meant to be run in an interactive python interpreter, so
that the different functions and variables can be tested.

	$ python
	>>>> from examples.test import *
	>>>> cm.is_leader()
	False
	>>>>
	...
