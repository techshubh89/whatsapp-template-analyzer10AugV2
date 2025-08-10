from flask import Flask, render_template, request, jsonify, send_file
import json
import io
from datetime import datetime
import os

app = Flask(__name__)

# Import analyzer only when needed to avoid Vercel import issues
def get_analyzer():
    try:
        from enhanced_analyzer import EnhancedWhatsAppAnalyzer
        return EnhancedWhatsAppAnalyzer()
    except ImportError as e:
        print(f"Import error: {e}")
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze_template():
    try:
        analyzer = get_analyzer()
        if not analyzer:
            return jsonify({'error': 'Analyzer not available'}), 500
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid JSON data'}), 400
            
        raw_template = data.get('raw_template', '')
        brand_context = data.get('brand_context', {})
        variables = data.get('variables', [])
        frame_image_url = data.get('frame_image_url', '')
        gupshup_logo_url = data.get('gupshup_logo_url', '')
        hero_cards = data.get('hero_cards', [])
        
        if not raw_template:
            return jsonify({'error': 'Template is required'}), 400
        
        # Perform comprehensive analysis
        results = analyzer.analyze_template_comprehensive(
            raw_template=raw_template,
            brand_context=brand_context,
            variables=variables,
            frame_image_url=frame_image_url,
            gupshup_logo_url=gupshup_logo_url,
            hero_cards=hero_cards
        )
        
        return jsonify(results)
        
    except Exception as e:
        print(f"Analysis error: {e}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@app.route('/api/export/<analysis_id>', methods=['GET'])
def export_results(analysis_id):
    try:
        # In a real app, you'd store results in a database
        # For demo purposes, we'll return a sample export
        sample_results = {
            "analysis_id": analysis_id,
            "timestamp": datetime.now().isoformat(),
            "status": "completed"
        }
        
        # Create JSON file
        json_str = json.dumps(sample_results, indent=2, default=str)
        
        # Return as downloadable file
        return send_file(
            io.BytesIO(json_str.encode()),
            mimetype='application/json',
            as_attachment=True,
            download_name=f'whatsapp_analysis_{analysis_id}.json'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

# Vercel requires this for serverless deployment
app.debug = False

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
