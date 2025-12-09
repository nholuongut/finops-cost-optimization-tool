#!/usr/bin/env python
import sys
from setuptools import setup


requirements = ["requests==2.32.4", "retrying==1.4.1"]

setup(
    name="katara-client",
    description="Katara Client",
    url="http://nholuongut.com",
    author="nholuongut",
    author_email="info@nholuongut.com",
    package_dir={"katara_client": ""},
    packages=["katara_client"],
    install_requires=requirements,
)
