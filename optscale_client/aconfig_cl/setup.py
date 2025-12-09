#!/usr/bin/env python
import sys
from setuptools import setup


setup(name='aconfig-cl',
      description='OptScale Async Config Client Prototype',
      author='nholuongut',
      url='http://nholuongut.com',
      author_email='info@nholuongut.com',
      package_dir={'aconfig_cl': ''},
      install_requires=['aiohttp==3.12.15'],
      packages=['aconfig_cl']
      )
