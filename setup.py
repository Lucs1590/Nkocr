import re
from pathlib import Path
from setuptools import setup

ROOT = Path(__file__).resolve().parent


def read(file_name: str) -> str:
    return (ROOT / file_name).read_text(encoding="utf-8")


long_description = read("README.md")
version = re.findall(r"[0-9]+\.[0-9]+\.[0-9]+", read("__version__.py"))[0]

setup(
    name="nkocr",
    version=version,
    description=(
        "This is a module to make specifics OCRs "
        "at food products and nutricional tables."
    ),
    url="https://github.com/Lucs1590/Nkocr",
    download_url="https://github.com/Lucs1590/Nkocr",
    license="Apache License 2.0",
    author="Lucas de Brito Silva",
    author_email="lucasbsilva29@gmail.com",
    py_modules=["nkocr", "auxiliary", "ocr_product", "ocr_table"],
    package_dir={"": "src"},
    package_data={"": ["dictionary/dictionary.pkl"]},
    long_description=long_description,
    long_description_content_type="text/markdown",
    keywords=[
        "ocr",
        "tesseract-ocr",
        "nk",
        "python3",
        "python-3",
        "food-products",
    ],
    classifiers=[
        "Natural Language :: English",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Healthcare Industry",
        "Development Status :: 5 - Production/Stable",
        "License :: OSI Approved :: Apache Software License",
        "Topic :: Communications :: Email",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Image Processing",
        "Topic :: Scientific/Engineering :: Image Recognition",
        "Topic :: Software Development :: Testing",
    ],
    python_requires=">=3.10",
    install_requires=[
        "tesseract==0.1.3",
        "pytesseract==0.3.13",
        "requests>=2.31.0",
        "Pillow>=10.2.0",
        "numpy>=2.0.0,<3.0.0",
        "opencv-contrib-python>=4.10.0,<5.0.0",
        "scikit-learn>=1.5.0",
        "gdown==6.5.2",
        "imutils==0.5.4",
        "symspellpy>=6.7.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-socket==0.8.1",
            "commitizen==4.20.1",
            "pre-commit==4.6.2",
        ]
    },
)
