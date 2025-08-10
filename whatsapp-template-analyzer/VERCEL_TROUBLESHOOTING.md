# 🔧 Vercel Deployment Troubleshooting Guide

If your Vercel deployment isn't working, follow these steps to fix common issues.

## 🚨 Common Vercel Issues & Solutions

### 1. **Import Errors**
**Problem**: `ModuleNotFoundError` or import failures
**Solution**: 
- Use `vercel_entry.py` instead of `vercel_app.py`
- Ensure `PYTHONPATH=.` is set in environment variables
- Check that all dependencies are in `vercel_requirements.txt`

### 2. **Build Failures**
**Problem**: Build process fails during deployment
**Solution**:
- Verify `vercel.json` points to `vercel_entry.py`
- Check that `vercel_requirements.txt` has exact versions
- Ensure no syntax errors in Python files

### 3. **Function Timeout**
**Problem**: Functions exceed 30-second limit
**Solution**:
- Optimize pandas operations
- Implement caching for repeated computations
- Break down complex operations

### 4. **Template Not Found**
**Problem**: HTML templates not loading
**Solution**:
- Ensure `templates/` directory is included
- Check file paths in `vercel.json`
- Verify template directory structure

## 🔍 Debugging Steps

### Step 1: Check Vercel Logs
1. Go to Vercel Dashboard
2. Select your project
3. Click "Functions" tab
4. Check for error messages

### Step 2: Test Health Endpoint
```bash
curl https://your-app.vercel.app/health
```
Expected response:
```json
{
  "status": "healthy",
  "analyzer": "available",
  "timestamp": "2024-01-01T00:00:00"
}
```

### Step 3: Check Function Status
```bash
curl https://your-app.vercel.app/api/health
```

## 🛠️ Quick Fixes

### Fix 1: Update Vercel Configuration
```json
{
  "version": 2,
  "builds": [
    {
      "src": "vercel_entry.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "vercel_entry.py"
    }
  ],
  "env": {
    "PYTHONPATH": "."
  }
}
```

### Fix 2: Use Minimal Requirements
```txt
flask==2.3.3
pandas==2.0.3
openpyxl==3.1.2
xlrd==2.0.1
```

### Fix 3: Check File Structure
```
your-project/
├── vercel_entry.py          # Main entry point
├── vercel.json             # Vercel config
├── vercel_requirements.txt # Dependencies
├── enhanced_analyzer.py    # Core engine
└── templates/
    └── index.html          # HTML template
```

## 🚀 Redeployment Steps

### 1. Update Files
- Replace `vercel_app.py` with `vercel_entry.py`
- Update `vercel.json` configuration
- Use `vercel_requirements.txt`

### 2. Commit Changes
```bash
git add .
git commit -m "Fix Vercel deployment issues"
git push origin main
```

### 3. Redeploy
- Vercel will automatically redeploy
- Check deployment logs for errors
- Test the health endpoint

## 📊 Performance Optimization

### 1. Lazy Loading
- Analyzer is loaded only when needed
- Reduces cold start time
- Improves function performance

### 2. Error Handling
- Graceful fallbacks for failures
- Detailed error messages
- Better debugging information

### 3. Caching
- Implement result caching
- Store analysis results temporarily
- Reduce computation overhead

## 🔐 Environment Variables

Set these in Vercel Dashboard:
```
PYTHONPATH=.
FLASK_ENV=production
```

## 📞 Getting Help

### 1. Check Vercel Status
- [Vercel Status Page](https://vercel-status.com/)
- [Vercel Documentation](https://vercel.com/docs)

### 2. Community Support
- [Vercel Community](https://github.com/vercel/vercel/discussions)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/vercel)

### 3. Project Issues
- Use GitHub Issues in your repository
- Include Vercel deployment logs
- Provide error messages and steps to reproduce

## ✅ Success Checklist

- [ ] `vercel_entry.py` is the main entry point
- [ ] `vercel.json` points to correct file
- [ ] `vercel_requirements.txt` has exact versions
- [ ] `templates/` directory is included
- [ ] Environment variables are set
- [ ] Health endpoint returns success
- [ ] Analysis endpoint works correctly

## 🎯 Alternative: Use Streamlit

If Vercel continues to have issues, consider using Streamlit Cloud:
- Easier deployment
- Better Python support
- Less configuration required
- More reliable for data science apps

---

**Need more help? Check the main DEPLOYMENT_GUIDE.md for comprehensive instructions.**
