from setuptools import find_packages,setup
from typing import List

def get_requirements() -> List[str]:
    requirement_lst: List[str] = []
    try:
        with open("requirements.txt") as f:
            lines = f.readlines()
            for line in lines:
                requirement = line.strip()
                if requirement and requirement != '-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("requirements.txt file not found. Please ensure it exists in the project directory.")
    return requirement_lst

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="farhan",
    author_email="thefarhankhan91@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)