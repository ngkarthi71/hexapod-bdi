from setuptools import find_packages
from setuptools import setup

setup(
    name='hexapod_pkg',
    version='0.0.0',
    packages=find_packages(
        include=('hexapod_pkg', 'hexapod_pkg.*')),
)
