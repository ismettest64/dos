#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="ping-dos-tools",
    version="1.0.0",
    author="Ping DoS Tools",
    author_email="",
    description="Eğitim amaçlı ping tabanlı DoS saldırı araçları",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/ping-dos-tools",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Education",
        "Topic :: Security",
    ],
    python_requires=">=3.6",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "ping-dos-simple=ping_dos_simple:main",
            "ping-dos-advanced=ping_dos_advanced:main",
        ],
    },
    keywords="ping, dos, ddos, network, security, education, testing",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/ping-dos-tools/issues",
        "Source": "https://github.com/yourusername/ping-dos-tools",
    },
)
