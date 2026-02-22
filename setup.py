from setuptools import setup, find_packages

with open("requirements.txt") as file:

    requirements = file.read().splitlines()


setup(
    name="ANIME_RECOMMENDER",
    version="0.1",
    author="WRam",
    packages=find_packages(),
    install_requires=requirements
)