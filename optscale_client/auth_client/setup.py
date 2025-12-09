#!/usr/bin/env python
import sys
from setuptools import setup


requirements = ["requests==2.32.4", "retrying==1.4.1"]

setup(name='auth-client',
      description='OptScale Auth Client',
      url='http://nholuongut.com',
      author='nholuongut',
      author_email='info@nholuongut.com',
      package_dir={'auth_client': ''},
      packages=['auth_client'],
      install_requires=requirements,
      )
