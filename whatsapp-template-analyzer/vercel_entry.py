"""
Vercel Entry Point for WhatsApp Template Analyzer
This file is optimized for Vercel's serverless environment
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import io
from datetime import datetime
import os

app = Flask(__name__)

# Lazy loading to avoid import issues on Vercel
_analyzer = None

def get_analyzer():
    global _analyzer
    if _analyzer is None:
        try:
            from enhanced_analyzer import EnhancedWhatsAppAnalyzer
            _analyzer = EnhancedWhatsAppAnalyzer()
        except Exception as e:
            print(f"Failed to load analyzer: {e}")
            _analyzer = None
    return _analyzer

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_template():
    try:
        analyzer = get_analyzer()
        if not analyzer:
            return jsonify({
                'error': 'Analyzer not available',
                'message': 'Please check the deployment configuration'
            }), 500
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
            
        raw_template = data.get('raw_template', '')
        brand_context = data.get('brand_context', {})
        
        if not raw_template:
            return jsonify({'error': 'Template is required'}), 400
        
        # Perform analysis with simplified parameters
        results = analyzer.analyze_template_comprehensive(
            raw_template=raw_template,
            brand_context=brand_context,
            variables=[],  # Empty list since variables not needed
            frame_image_url='',  # Empty string since not needed
            gupshup_logo_url='',  # Empty string since not needed
            hero_cards=[]  # Empty list since not needed
        )
        
        return jsonify(results)
        
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({
            'error': 'Analysis failed',
            'message': str(e),
            'type': 'analysis_error'
        }), 500

@app.route('/api/health')
def health():
    analyzer_status = "available" if get_analyzer() else "unavailable"
    return jsonify({
        'status': 'healthy',
        'analyzer': analyzer_status,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/health')
def health_check():
    return health()

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# Vercel configuration
app.debug = False

# For local development
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
