from setuptools import setup, find_packages

setup(
    name="cache-optimizer",
    version="1.1.0",
    description="Distributed Build Cache Diagnostics and Reliability Tool",
    author="Manav Anandani",
    author_email="manavanandani304@gmail.com",
    packages=find_packages(),
    install_requires=[
        "PyYAML",
        "rich",
        "tabulate",
        "click",
        "requests",
        "jinja2",
    ],
    entry_points={
        "console_scripts": [
            "cache-optimizer=src.cli:main",
        ],
    },
    python_requires=">=3.11",
)
