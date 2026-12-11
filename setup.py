from setuptools import setup

with open("README_PR.md", "r") as f:
    long_description = f.read()

setup(
    name='danker',
    version='0.9.0',
    url='https://github.com/athalhammer/danker',
    author='Andreas Thalhammer',
    author_email='andreas@thalhammer.bayern',
    description='Compute PageRank on large graphs with ' +
                'off-the-shelf hardware.',
    license_expression='GPL-3.0-or-later',
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=['danker'],
    classifiers=[
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Operating System :: OS Independent',
        'Topic :: Scientific/Engineering :: Information Analysis',
    ],
    python_requires='>=3.11',
    install_requires=[]
)
