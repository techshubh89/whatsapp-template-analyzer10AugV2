#!/bin/bash

echo "🚀 Creating WhatsApp Template Analyzer Deployment Package..."
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Python is not installed. Please install Python 3.7+ first."
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Run the package creation script
$PYTHON_CMD create_deployment_package.py

echo
echo "✅ Package creation complete!"
echo "📦 Check the ZIP file in your current directory"
echo "🚀 Ready for deployment to Vercel and Streamlit!"
echo

# Make the script executable
chmod +x create_package.sh
