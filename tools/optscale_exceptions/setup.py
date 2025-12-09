#!/usr/bin/env python
import sys
from setuptools import setup


requirements = ['tornado==6.5', 'requests==2.32.4']

setup(name='optscale-exceptions',
      description='OptScale Exceptions',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'optscale_exceptions': ''},
      packages=['optscale_exceptions'],
      install_requires=requirements,
      )
