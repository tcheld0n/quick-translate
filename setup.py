from setuptools import setup, find_packages

setup(
    name="quick-translate",
    version="0.1.0",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "pynput>=1.7.6",
        "deep-translator>=1.11.4",
        "pyyaml>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "quick-translate=quick_translate.__main__:main",
        ],
    },
)
