#!/usr/bin/env python
from setuptools import setup


requirements = ["requests==2.32.4", "retrying>=1.4.1"]

setup(name='insider-client',
      description='nholuongut Insider Client',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'insider_client': ''},
      packages=['insider_client'],
      install_requires=requirements,
      )
