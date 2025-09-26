from setuptools import setup, find_packages

setup(
    name='simple_calculator',
    version='1.0.0',
    description='A simple graphical calculator application.',
    author='arti0011',
    author_email='gherasimarteomka@mail.com',
    packages=find_packages(),
    install_requires=[
        'tkinter'
    ],
    entry_points={
        'console_scripts': [
            'simplecalc=src.main:run_app'
        ]
    }
)