import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="PseudoTelnet",
    version="0.0.1",
    author="JCZD",
    author_email="jzcz@engrenage.ch",
    description="'pseudo' is some form of full duplex user interface",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/petaflot/pseudotelnet",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.12.12',    # or lower
)
