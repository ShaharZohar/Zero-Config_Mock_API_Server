from setuptools import setup, find_packages

setup(
    name='Zero-Config_Mock_API_Server',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'fastapi==0.91.0',
        'pathlib2==2.5.1',
        'pyyaml==6.0',
        'uvicorn==0.18.2'
    ],
    entry_points={
        'console_scripts': [
            'mock-api-server=src.main:main',
        ],
    },
)