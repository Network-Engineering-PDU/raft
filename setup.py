import re
from setuptools import setup, find_namespace_packages


with open("README.md", "r") as f:
    long_description = f.read()

setup(
    name="ttraft",
    version="1.0.0",
    license="proprietary and confidential",
    url="https://bitbucket.org/tychetools/raft",
    project_urls={
        "Documentation": "",
        "Code": "https://bitbucket.org/tychetools/raft",
        "Issue tracker": "",
    },
    author="TycheTools",
    maintainer="TycheTools FW Team",
    maintainer_email="info@tychetools.com",
    description="TycheTools raft implementation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=setuptools.find_packages(),
    install_requires=[
        "msgpack==1.0.2"
    ],
    python_requires=">=3.7",
)
