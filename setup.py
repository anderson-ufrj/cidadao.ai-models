"""
Setup configuration for Cidadão.AI Models package.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="cidadao-ai-models",
    version="1.0.0",
    author="Anderson Henrique da Silva",
    author_email="andersonhs27@gmail.com",
    description="Specialized ML models for Brazilian government transparency analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/anderson-ntlabs/cidadao.ai-models",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.11",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-asyncio>=0.21.0",
            "pytest-cov>=4.1.0",
            "black>=23.0.0",
            "ruff>=0.1.0",
            "mypy>=1.8.0",
        ],
        "notebooks": [
            "jupyter>=1.0.0",
            "matplotlib>=3.7.0",
            "seaborn>=0.12.0",
            "plotly>=5.17.0",
        ],
        "gpu": [
            "torch[gpu]>=2.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "cidadao-models=src.cli:main",
        ],
    },
    keywords="transparency, government, brazil, machine-learning, anomaly-detection",
    project_urls={
        "Bug Reports": "https://github.com/anderson-ntlabs/cidadao.ai-models/issues",
        "Source": "https://github.com/anderson-ntlabs/cidadao.ai-models",
        "Documentation": "https://github.com/anderson-ntlabs/cidadao.ai-models/wiki",
    },
)