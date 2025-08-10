#!/usr/bin/env python3
"""
Deployment Package Creator for WhatsApp Template Analyzer
Creates a deployment-ready package for both Vercel and Streamlit
"""

import os
import shutil
import zipfile
from datetime import datetime

def create_deployment_package():
    """Create a deployment package with all necessary files"""
    
    # Package name with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    package_name = f"whatsapp-analyzer-deployment-{timestamp}"
    
    # Create package directory
    if os.path.exists(package_name):
        shutil.rmtree(package_name)
    os.makedirs(package_name)
    
    # Files to include in the package
    core_files = [
        'enhanced_analyzer.py',
        'enhanced_streamlit_app.py',
        'vercel_app.py',
        'vercel_entry.py',
        'requirements.txt',
        'vercel_requirements.txt',
        'vercel.json',
        'README.md',
        'DEPLOYMENT_GUIDE.md',
        'DEPLOYMENT_README.md',
        'VERCEL_TROUBLESHOOTING.md',
        'MIT-LICENSE'
    ]
    
    # Copy core files
    print("📁 Copying core files...")
    for file in core_files:
        if os.path.exists(file):
            shutil.copy2(file, package_name)
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} (not found)")
    
    # Create templates directory and copy HTML
    print("\n📁 Creating templates directory...")
    templates_dir = os.path.join(package_name, 'templates')
    os.makedirs(templates_dir)
    
    if os.path.exists('templates/index.html'):
        shutil.copy2('templates/index.html', templates_dir)
        print("  ✅ templates/index.html")
    else:
        print("  ❌ templates/index.html (not found)")
    
    # Create .streamlit directory and config
    print("\n📁 Creating .streamlit directory...")
    streamlit_dir = os.path.join(package_name, '.streamlit')
    os.makedirs(streamlit_dir)
    
    # Create Streamlit config
    streamlit_config = """[global]
developmentMode = false

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false
"""
    
    with open(os.path.join(streamlit_dir, 'config.toml'), 'w') as f:
        f.write(streamlit_config)
    print("  ✅ .streamlit/config.toml")
    
    # Create deployment instructions
    print("\n📝 Creating deployment instructions...")
    
    # Vercel instructions
    vercel_instructions = """# 🚀 Quick Vercel Deployment

## ⚠️ IMPORTANT: Use vercel_entry.py
The main entry point for Vercel is now `vercel_entry.py` (not `vercel_app.py`).

## 1. Push to GitHub
```bash
git add .
git commit -m "Add Vercel deployment files"
git push origin main
```

## 2. Deploy to Vercel
1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click "New Project"
3. Import your GitHub repository
4. Configure:
   - Framework Preset: Other
   - Install Command: `pip install -r vercel_requirements.txt`
5. Click "Deploy"

## 3. Environment Variables
Set these in Vercel Dashboard:
- PYTHONPATH=.
- FLASK_ENV=production

## 4. Access Your App
Your app will be available at: `https://your-project-name.vercel.app`

## 5. Troubleshooting
If you encounter issues, check `VERCEL_TROUBLESHOOTING.md` for solutions.
"""
    
    with open(os.path.join(package_name, 'VERCEL_DEPLOYMENT.md'), 'w') as f:
        f.write(vercel_instructions)
    print("  ✅ VERCEL_DEPLOYMENT.md")
    
    # Streamlit instructions
    streamlit_instructions = """# 📱 Quick Streamlit Deployment

## 1. Push to GitHub
```bash
git add .
git commit -m "Add Streamlit deployment files"
git push origin main
```

## 2. Deploy to Streamlit Cloud
1. Go to [Streamlit Cloud](https://streamlit.io/cloud)
2. Click "New app"
3. Select your GitHub repository
4. Set main file: `enhanced_streamlit_app.py`
5. Click "Deploy"

## 3. Access Your App
Your app will be available at: `https://your-app-name.streamlit.app`

## 4. Troubleshooting
Streamlit deployment is generally more reliable than Vercel for Python apps.
"""
    
    with open(os.path.join(package_name, 'STREAMLIT_DEPLOYMENT.md'), 'w') as f:
        f.write(streamlit_instructions)
    print("  ✅ STREAMLIT_DEPLOYMENT.md")
    
    # Create ZIP package
    print(f"\n📦 Creating ZIP package: {package_name}.zip")
    with zipfile.ZipFile(f"{package_name}.zip", 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(package_name):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, package_name)
                zipf.write(file_path, arcname)
    
    print(f"  ✅ {package_name}.zip created successfully!")
    
    # Clean up temporary directory
    shutil.rmtree(package_name)
    print(f"\n🧹 Cleaned up temporary directory: {package_name}")
    
    # Final instructions
    print(f"\n🎉 Deployment package created successfully!")
    print(f"📦 Package: {package_name}.zip")
    print(f"📖 Read DEPLOYMENT_GUIDE.md for detailed instructions")
    print(f"🚀 Quick deploy files:")
    print(f"   - VERCEL_DEPLOYMENT.md")
    print(f"   - STREAMLIT_DEPLOYMENT.md")
    print(f"🔧 Vercel troubleshooting: VERCEL_TROUBLESHOOTING.md")
    
    return f"{package_name}.zip"

if __name__ == "__main__":
    try:
        package_file = create_deployment_package()
        print(f"\n✅ Deployment package ready: {package_file}")
        print("🚀 You can now upload this ZIP to GitHub and deploy!")
        print("\n💡 TIP: If Vercel continues to have issues, Streamlit is more reliable for Python apps.")
    except Exception as e:
        print(f"❌ Error creating deployment package: {e}")
        import traceback
        traceback.print_exc()
