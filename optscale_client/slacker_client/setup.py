#!/usr/bin/env python
import sys
from setuptools import setup

requirements = [
      "requests==2.32.4",
      "retrying>=1.3.3"
]

setup(name='slacker-client',
      description='OptScale Slacker API Client',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'slacker_client': ''},
      packages=['slacker_client'],
      install_requires=requirements,
      )
