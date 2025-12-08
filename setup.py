from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="online-payment-fraud-detection",
    version="1.0.0",
    author="Hereakash",
    author_email="",
    description="AI-powered fraud detection system for online payment transactions",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Hereakash/online-payment-fraud-detection",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Office/Business :: Financial",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "fraud-detection-validate=validate_setup:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.pkl", "*.csv"],
    },
    keywords="fraud detection, machine learning, payment, security, streamlit",
    project_urls={
        "Bug Reports": "https://github.com/Hereakash/online-payment-fraud-detection/issues",
        "Source": "https://github.com/Hereakash/online-payment-fraud-detection",
    },
)
