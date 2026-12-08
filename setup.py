from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="calculadora-git",
    version="0.1.0",
    author="JosephCss",
    description="Una calculadora simple",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/JosephCss/CalcGit",
    packages=find_packages(),
    license="MIT",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
