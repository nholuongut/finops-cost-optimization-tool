#!/usr/bin/env python
from setuptools import setup

requirements = [
      'clickhouse-connect==0.8.15',
]

setup(name='optscale-data',
      description='OptScale Data utils',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'optscale_data': ''},
      packages=['optscale_data'],
      install_requires=requirements,
      )
