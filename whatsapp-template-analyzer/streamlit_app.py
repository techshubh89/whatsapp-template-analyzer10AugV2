#!/usr/bin/env python3
"""
Streamlit entry point for WhatsApp Template Analyzer
This file is used for deployment on Streamlit Cloud and other platforms
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import and run the main application
from app import main

if __name__ == "__main__":
    main() 