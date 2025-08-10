# 🚀 Deployment Guide

This guide provides instructions for deploying the WhatsApp Template Analyzer on various platforms.

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (for version control)

## 🌐 Streamlit Cloud Deployment

### 1. Prepare Your Repository

1. **Fork or Clone** this repository to your GitHub account
2. **Update the repository URL** in `setup.py` with your GitHub username
3. **Commit and push** your changes

### 2. Deploy on Streamlit Cloud

1. **Visit [Streamlit Cloud](https://streamlit.io/cloud)**
2. **Sign in** with your GitHub account
3. **Click "New app"**
4. **Select your repository** and branch
5. **Set the main file path** to: `streamlit_app.py`
6. **Click "Deploy"**

### 3. Configuration

The app will automatically use the settings from `.streamlit/config.toml`:
- **Theme**: WhatsApp green (#25D366)
- **Headless mode**: Enabled for cloud deployment
- **CORS**: Disabled for security

## 🐳 Docker Deployment

### 1. Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### 2. Build and Run

```bash
# Build the Docker image
docker build -t whatsapp-template-analyzer .

# Run the container
docker run -p 8501:8501 whatsapp-template-analyzer
```

## ☁️ Heroku Deployment

### 1. Create Procfile

```
web: streamlit run streamlit_app.py --server.port=$PORT --server.address=0.0.0.0
```

### 2. Create runtime.txt

```
python-3.9.18
```

### 3. Deploy

```bash
# Install Heroku CLI
# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main
```

## 🐍 Local Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/whatsapp-template-analyzer.git
cd whatsapp-template-analyzer
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Application

```bash
# Option 1: Direct run
streamlit run app.py

# Option 2: Using the entry point
python run.py

# Option 3: Using the package
python -m streamlit run streamlit_app.py
```

## 🔧 Environment Variables

For production deployment, consider setting these environment variables:

```bash
# Streamlit configuration
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_ADDRESS=0.0.0.0
export STREAMLIT_SERVER_HEADLESS=true

# Application settings
export WHATSAPP_ANALYZER_DEBUG=false
export WHATSAPP_ANALYZER_LOG_LEVEL=INFO
```

## 📊 Performance Optimization

### 1. Install Watchdog (Recommended)

```bash
# For macOS
xcode-select --install
pip install watchdog

# For Linux
sudo apt-get install inotify-tools
pip install watchdog

# For Windows
pip install watchdog
```

### 2. Memory Optimization

- The app is optimized for low memory usage
- Batch processing is limited to 1000 templates per upload
- Results are cached for better performance

## 🔒 Security Considerations

1. **Input Validation**: All user inputs are validated
2. **File Upload Limits**: CSV/Excel files are limited to 10MB
3. **CORS Protection**: Disabled for cloud deployment
4. **XSS Protection**: Enabled by default

## 📈 Monitoring

### 1. Health Check

The app provides a health check endpoint:
```
GET /_stcore/health
```

### 2. Logs

Monitor application logs for:
- Template analysis requests
- Error messages
- Performance metrics

## 🛠️ Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Find and kill the process
   lsof -ti:8501 | xargs kill -9
   ```

2. **Dependencies Not Found**
   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt --force-reinstall
   ```

3. **Streamlit Not Found**
   ```bash
   # Install streamlit globally
   pip install streamlit
   ```

### Support

For deployment issues:
1. Check the [Streamlit documentation](https://docs.streamlit.io/)
2. Review the application logs
3. Create an issue in the GitHub repository

## 🎯 Production Checklist

- [ ] Environment variables configured
- [ ] SSL certificate installed (if required)
- [ ] Domain configured
- [ ] Monitoring set up
- [ ] Backup strategy implemented
- [ ] Performance testing completed
- [ ] Security audit passed

---

**Happy Deploying! 🚀** 