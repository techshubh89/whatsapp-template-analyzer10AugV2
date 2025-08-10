from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="whatsapp-template-analyzer",
    version="1.0.0",
    author="WhatsApp Template Analyzer Team",
    author_email="support@whatsapp-analyzer.com",
    description="A comprehensive dashboard for analyzing and enhancing WhatsApp Business API templates",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/whatsapp-template-analyzer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Communications :: Chat",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Linguistic",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "whatsapp-analyzer=app:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.csv", "*.json", "*.md"],
    },
    keywords="whatsapp, template, analyzer, marketing, utility, business, api, streamlit",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/whatsapp-template-analyzer/issues",
        "Source": "https://github.com/yourusername/whatsapp-template-analyzer",
        "Documentation": "https://github.com/yourusername/whatsapp-template-analyzer#readme",
    },
) 