#!/usr/bin/env python
import sys
from setuptools import setup

requirements = ['requests==2.32.4', 'SQLAlchemy==1.3.24',
                'optscale-exceptions==0.0.0', 'netaddr==0.7.19']

setup(name='optscale-types',
      description='OptScale Types',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'optscale_types': ''},
      packages=['optscale_types'],
      install_requires=requirements,
      )
