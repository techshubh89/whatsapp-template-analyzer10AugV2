import streamlit as st
import json
import pandas as pd
from enhanced_analyzer import EnhancedWhatsAppAnalyzer
import pyperclip
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="WhatsApp Template Analyzer",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #25D366;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #128C7E;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .analysis-box {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    .whatsapp-preview {
        background-color: #f0f2f5;
        border: 2px solid #25d366;
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
        position: relative;
    }
    .whatsapp-preview::before {
        content: "📱 WhatsApp Preview";
        position: absolute;
        top: -12px;
        left: 20px;
        background: #25d366;
        color: white;
        padding: 5px 15px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    .whatsapp-message {
        background: white;
        border-radius: 15px;
        padding: 15px;
        margin: 10px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        max-width: 80%;
        position: relative;
    }
    .whatsapp-message::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: -10px;
        width: 0;
        height: 0;
        border: 10px solid transparent;
        border-right-color: white;
        border-bottom: 0;
    }
    .whatsapp-time {
        font-size: 11px;
        color: #667781;
        text-align: right;
        margin-top: 5px;
    }
    .sample-templates {
        background: #e3f2fd;
        border-radius: 15px;
        padding: 20px;
        margin: 20px 0;
    }
    .sample-btn {
        background: #2196f3;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 15px;
        margin: 5px;
        font-size: 12px;
        transition: all 0.3s ease;
    }
    .copy-button {
        background-color: #25D366;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
        margin: 0.5rem 0;
    }
    .export-button {
        background-color: #128C7E;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">WhatsApp Template Analyzer</h1>', unsafe_allow_html=True)
    
    # Initialize analyzer
    if 'analyzer' not in st.session_state:
        st.session_state.analyzer = EnhancedWhatsAppAnalyzer()
    
    # Sidebar for input
    with st.sidebar:
        st.header("📝 Template Input")
        
        # Template content
        raw_template = st.text_area(
            "Template Content",
            placeholder="Paste your WhatsApp template here...",
            height=200,
            help="Enter the WhatsApp message template you want to analyze"
        )
        
        # Brand context (optional)
        brand_context = st.text_area(
            "Brand Context (Optional)",
            placeholder="Describe your brand, industry, target audience...",
            height=100,
            help="Optional: Provide context about your brand for better analysis"
        )
        
        # Sample templates
        st.subheader("💡 Sample Templates")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📢 Marketing", key="marketing_sample"):
                st.session_state.sample_type = "marketing"
            if st.button("🛒 Order", key="order_sample"):
                st.session_state.sample_type = "order"
        
        with col2:
            if st.button("🆘 Support", key="support_sample"):
                st.session_state.sample_type = "support"
            if st.button("⏰ Reminder", key="reminder_sample"):
                st.session_state.sample_type = "reminder"
        
        # Load sample if selected
        if 'sample_type' in st.session_state:
            sample_templates = {
                "marketing": """Fresh produce alert! 🌱

Hi there! Get 15% off your first same-day delivery order! 

Use code FRESH15 at checkout. Order now and get the best locally-sourced fruits and veggies delivered right to your door! 🍎🥬

Start shopping today!""",
                
                "order": """Order confirmed! ✅

You've ordered 1 x Fresh Fruit Basket (Seasonal Selection) with same-day delivery.

Order number: J872893
Your order total is $25.00

Delivery time: 12:00 PM - 1:00 PM

Track your order below!""",
                
                "support": """Hi! We're here to help! 🆘

How can we assist you today? You can:

• Check order status
• Report an issue
• Request a refund
• Get product info

We typically respond within 2 hours.""",
                
                "reminder": """Don't forget! ⏰

Your appointment is tomorrow at 2:00 PM.

Location: 123 Main Street
Duration: 1 hour

Please arrive 10 minutes early.

Need to reschedule? Reply with "RESCHEDULE" """
            }
            
            if st.session_state.sample_type in sample_templates:
                raw_template = sample_templates[st.session_state.sample_type]
                st.session_state.raw_template = raw_template
                del st.session_state.sample_type
        
        # Analysis button
        analyze_button = st.button(
            "🔍 Analyze Template",
            type="primary",
            use_container_width=True,
            disabled=not raw_template.strip()
        )
    
    # Main content area
    if analyze_button and raw_template.strip():
        with st.spinner("Analyzing template..."):
            try:
                # Perform analysis with simplified parameters
                results = st.session_state.analyzer.analyze_template_comprehensive(
                    raw_template=raw_template,
                    brand_context=brand_context if brand_context else {},
                    variables=[],  # Empty list since variables not needed
                    frame_image_url='',  # Empty string since not needed
                    gupshup_logo_url='',  # Empty string since not needed
                    hero_cards=[]  # Empty list since not needed
                )
                
                # Display WhatsApp preview
                display_whatsapp_preview(raw_template)
                
                # Display comprehensive results
                display_comprehensive_results(results, st.session_state.analyzer)
                
                # Export options
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("📋 Copy Results", use_container_width=True):
                        formatted_results = format_results_for_copy(results)
                        pyperclip.copy(formatted_results)
                        st.success("Results copied to clipboard!")
                
                with col2:
                    if st.button("💾 Export JSON", use_container_width=True):
                        download_json(results)
                
            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")
                st.exception(e)
    
    elif not raw_template.strip():
        st.info("👈 Please enter a template in the sidebar to begin analysis.")
    
    # Instructions
    with st.expander("📖 How to Use"):
        st.markdown("""
        **1. Enter Template**: Paste your WhatsApp message template in the sidebar
        
        **2. Add Context**: Optionally describe your brand for better analysis
        
        **3. Analyze**: Click the analyze button to get comprehensive insights
        
        **4. Preview**: See how your message will appear on WhatsApp
        
        **5. Export**: Copy results or download as JSON
        
        **Sample Templates**: Use the sample buttons to see examples
        """)

def display_whatsapp_preview(template):
    """Display WhatsApp-style preview of the template"""
    st.markdown('<h3 class="section-header">📱 WhatsApp Preview</h3>', unsafe_allow_html=True)
    
    # Create WhatsApp-style preview
    current_time = datetime.now().strftime("%I:%M %p")
    
    st.markdown(f"""
    <div class="whatsapp-preview">
        <div class="whatsapp-message">
            <div>{template.replace(chr(10), '<br>')}</div>
            <div class="whatsapp-time">{current_time}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def display_comprehensive_results(results, analyzer):
    """Display comprehensive analysis results"""
    
    # Variables detection
    st.markdown('<h3 class="section-header">🔤 Variables Detected</h3>', unsafe_allow_html=True)
    if results['variables']:
        variables_text = ", ".join([f"`{{{{{var}}}}}`" for var in results['variables']])
        st.info(f"**Variables found:** {variables_text}")
    else:
        st.info("No variables detected in the template.")
    
    # Classification
    st.markdown('<h3 class="section-header">🏷️ Template Classification</h3>', unsafe_allow_html=True)
    classification = results['classification']
    
    category_class = "marketing" if classification['type'] == "Marketing" else "utility"
    st.markdown(f"""
    <div class="analysis-box {category_class}">
        <h4>Type: {classification['type']}</h4>
        <p><strong>Confidence:</strong> {classification['confidence']}</p>
        <p><strong>Reasoning:</strong> {classification['reasoning']}</p>
        <p><strong>Marketing Score:</strong> {classification['marketing_score']}</p>
        <p><strong>Utility Score:</strong> {classification['utility_score']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Policy compliance
    st.markdown('<h3 class="section-header">✅ Policy Compliance</h3>', unsafe_allow_html=True)
    policy_check = results['policy_check']
    
    if policy_check['compliant']:
        st.success("✅ Template is compliant with WhatsApp policies!")
    else:
        st.error("❌ Template has compliance issues:")
        for issue in policy_check['issues']:
            st.error(f"• {issue}")
        
        if policy_check['risk_flags']:
            st.warning(f"**Risk Flags:** {', '.join(policy_check['risk_flags'])}")
    
    # Enhanced variants (for Marketing only)
    if results['enhanced_variants']:
        st.markdown('<h3 class="section-header">🚀 Enhanced Marketing Variants</h3>', unsafe_allow_html=True)
        
        for i, variant in enumerate(results['enhanced_variants']):
            with st.expander(f"{variant['name']} - {variant['description']}"):
                st.markdown(f"""
                <div class="enhanced-variant">
                    <h5>{variant['name']}</h5>
                    <p><em>{variant['description']}</em></p>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px; border: 1px solid #ddd;">
                        <pre style="white-space: pre-wrap;">{variant['content']}</pre>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Copy button
                if st.button(f"Copy {variant['name']}", key=f"copy_variant_{i}"):
                    pyperclip.copy(variant['content'])
                    st.success("Copied to clipboard!")
    
    # 24-hour strategy
    if results['strategy_24h']['inside_24h'] or results['strategy_24h']['reopen_after_24h']:
        st.markdown('<h3 class="section-header">⏰ 24-Hour Strategy</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if results['strategy_24h']['inside_24h']:
                st.markdown("""
                <div class="strategy-box">
                    <h5>Inside 24h - Respectful Reminder</h5>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px;">
                        <pre style="white-space: pre-wrap;">{}</pre>
                    </div>
                </div>
                """.format(results['strategy_24h']['inside_24h']), unsafe_allow_html=True)
        
        with col2:
            if results['strategy_24h']['reopen_after_24h']:
                st.markdown("""
                <div class="strategy-box">
                    <h5>After 24h - Compliant Re-open</h5>
                    <div style="background-color: white; padding: 1rem; border-radius: 5px;">
                        <pre style="white-space: pre-wrap;">{}</pre>
                    </div>
                </div>
                """.format(results['strategy_24h']['reopen_after_24h']), unsafe_allow_html=True)
    
    # Frame preview
    st.markdown('<h3 class="section-header">🖼️ Frame Preview</h3>', unsafe_allow_html=True)
    frame_preview = results['frame_preview']
    
    st.markdown(f"""
    <div class="frame-preview">
        <h5>WhatsApp Frame Configuration</h5>
        <div style="background-color: white; padding: 1rem; border-radius: 5px;">
            <p><strong>Frame Image:</strong> {frame_preview['frame_image_url'] or 'None'}</p>
            <p><strong>Overlay Logo:</strong> {frame_preview['overlay_logo_url'] or 'None'}</p>
            <p><strong>Top Badge:</strong> {frame_preview['top_badge_text']}</p>
            <p><strong>Subhead:</strong> {frame_preview['subhead_text']}</p>
            <p><strong>Primary Button:</strong> {frame_preview['primary_button_label']}</p>
            <p><strong>Unsubscribe Line:</strong> {frame_preview['unsubscribe_line']}</p>
            
            <h6>Body Lines:</h6>
            <ul>
                {''.join([f'<li>{line}</li>' for line in frame_preview['body_lines']])}
            </ul>
            
            {f'<h6>Hero Cards:</h6><ul>{"".join([f"<li>{card}</li>" for card in frame_preview["hero_cards"]])}</ul>' if frame_preview['hero_cards'] else ''}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Engagement score
    st.markdown('<h3 class="section-header">📊 Engagement Score</h3>', unsafe_allow_html=True)
    engagement = results['engagement_score']
    
    st.markdown(f"""
    <div class="engagement-score">
        <h4>Overall Score: {engagement['overall_score']}/100</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Factor breakdown
    factors = engagement['factors']
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Clarity", f"{factors['clarity']}/100")
        st.metric("Relevance", f"{factors['relevance']}/100")
    
    with col2:
        st.metric("Urgency", f"{factors['urgency']}/100")
        st.metric("Interactivity", f"{factors['interactivity']}/100")
    
    with col3:
        st.metric("Personalization", f"{factors['personalization']}/100")
        st.metric("Trust", f"{factors['trust']}/100")
    
    # Export options
    st.markdown('<h3 class="section-header">💾 Export Results</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📋 Copy All Results to Clipboard"):
            results_text = format_results_for_copy(results)
            pyperclip.copy(results_text)
            st.success("All results copied to clipboard!")
    
    with col2:
        if st.button("📄 Export as JSON"):
            download_json(results)
    
    # Raw results (collapsible)
    with st.expander("🔍 View Raw Analysis Data"):
        st.json(results)

def format_results_for_copy(results):
    """Format results for clipboard copy"""
    text = "WhatsApp Template Analysis Results\n"
    text += "=" * 40 + "\n\n"
    
    # Basic info
    text += f"Template Type: {results['classification']['type']}\n"
    text += f"Confidence: {results['classification']['confidence']}\n"
    text += f"Engagement Score: {results['engagement_score']['overall_score']}/100\n\n"
    
    # Variables
    if results['variables']:
        text += f"Variables: {', '.join(results['variables'])}\n\n"
    
    # Policy compliance
    if not results['policy_check']['compliant']:
        text += "⚠️ Compliance Issues:\n"
        for issue in results['policy_check']['issues']:
            text += f"• {issue}\n"
        text += "\n"
    
    # Enhanced variants
    if results['enhanced_variants']:
        text += "🚀 Enhanced Variants:\n"
        for variant in results['enhanced_variants']:
            text += f"\n{variant['name']}:\n{variant['content']}\n"
    
    return text

def download_json(results):
    """Download results as JSON file"""
    # Remove raw template from download to reduce file size
    download_data = results.copy()
    if 'raw_template' in download_data:
        del download_data['raw_template']
    
    json_str = json.dumps(download_data, indent=2, default=str)
    
    st.download_button(
        label="Download JSON",
        data=json_str,
        file_name=f"whatsapp_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

if __name__ == "__main__":
    main()
