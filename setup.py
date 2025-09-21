"""
Create wheel

Use: python setup.py bdist_wheel
"""

from setuptools import setup

_ = setup(
    name="p_requests",
    version="0.0.2",
    packages=["p_requests"],
    url="https://github.com/VBenevides/p_requests",
    license="MIT",
    author="Vinicius Benevides",
    author_email="viniciusm.benevides@gmail.com",
    description="Library for sending requests in parallel with retry",
    install_requires=["httpx"],
)
