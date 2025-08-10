@echo off
echo 🚀 Creating WhatsApp Template Analyzer Deployment Package...
echo.

python create_deployment_package.py

echo.
echo ✅ Package creation complete!
echo 📦 Check the ZIP file in your current directory
echo 🚀 Ready for deployment to Vercel and Streamlit!
echo.
pause
