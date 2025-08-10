import streamlit as st
import pandas as pd
import json
import re
from typing import Dict, List, Tuple
import pyperclip
from datetime import datetime
import io

# Page configuration
st.set_page_config(
    page_title="WhatsApp Template Analyzer & Enhancer",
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
    .category-box {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .marketing {
        background-color: #FFE6E6;
        border-left: 5px solid #FF4444;
    }
    .utility {
        background-color: #E6F3FF;
        border-left: 5px solid #0066CC;
    }
    .enhanced-version {
        background-color: #F0F8FF;
        border: 1px solid #87CEEB;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .nudge-variant {
        background-color: #FFF8DC;
        border: 1px solid #DAA520;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .utility-compliant {
        background-color: #F0FFF0;
        border: 1px solid #90EE90;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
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
    .quick-reply-buttons {
        background-color: #E8F5E8;
        border: 2px solid #25D366;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .quick-reply-button {
        display: inline-block;
        background-color: #25D366;
        color: white;
        padding: 0.5rem 1rem;
        margin: 0.25rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 0.9rem;
        text-align: center;
        min-width: 120px;
    }
</style>
""", unsafe_allow_html=True)

class WhatsAppTemplateAnalyzer:
    def __init__(self):
        # Marketing keywords and patterns
        self.marketing_keywords = [
            'offer', 'discount', 'sale', 'deal', 'promotion', 'limited time', 'exclusive',
            'buy now', 'shop now', 'order now', 'get started', 'sign up', 'subscribe',
            'free trial', 'special price', 'flash sale', 'clearance', 'bonus', 'reward',
            'cashback', 'referral', 'invite', 'earn', 'save', 'win', 'contest',
            'promo', 'coupon', 'voucher', 'bundle', 'package', 'premium', 'upgrade',
            'premium', 'vip', 'exclusive access', 'early access', 'pre-order',
            'limited edition', 'special offer', 'best price', 'lowest price',
            'hot deal', 'amazing offer', 'incredible deal', 'don\'t miss out',
            'act now', 'hurry', 'last chance', 'final call', 'urgent', 'important'
        ]
        
        # Utility keywords and patterns
        self.utility_keywords = [
            'order confirmation', 'delivery update', 'tracking', 'shipping',
            'account update', 'password reset', 'login alert', 'security',
            'appointment', 'booking', 'reservation', 'schedule', 'reminder',
            'payment confirmation', 'transaction', 'receipt', 'invoice',
            'service update', 'maintenance', 'status update', 'notification',
            'verification', 'otp', 'code', 'pin', 'authentication',
            'welcome', 'thank you', 'feedback', 'support', 'help',
            'policy update', 'terms', 'privacy', 'settings', 'preferences'
        ]
        
        # Emojis for different contexts
        self.emojis = {
            'lifestyle': ['🌟', '✨', '💫', '🎉', '🔥', '💎', '⭐'],
            'ecommerce': ['🛍️', '📦', '🎁', '💳', '💰', '🏷️', '🛒'],
            'service': ['✅', '📋', '📞', '💼', '🔧', '⚙️', '📱'],
            'reminder': ['⏰', '📅', '🔔', '📝', '💡', '🎯', '📌']
        }

    def classify_template(self, text: str) -> Tuple[str, str]:
        """Classify template as Marketing or Utility based on content"""
        text_lower = text.lower()
        
        # Count marketing and utility indicators
        marketing_score = 0
        utility_score = 0
        
        # Check for marketing keywords
        for keyword in self.marketing_keywords:
            if keyword in text_lower:
                marketing_score += 1
        
        # Check for utility keywords
        for keyword in self.utility_keywords:
            if keyword in text_lower:
                utility_score += 1
        
        # Check for promotional patterns
        promotional_patterns = [
            r'\b(?:buy|purchase|order|shop|get|download|sign up|subscribe)\b',
            r'\b(?:offer|deal|discount|sale|promotion|bonus|reward)\b',
            r'\b(?:limited time|hurry|act now|don\'t miss|last chance)\b',
            r'\b(?:free|trial|exclusive|vip|premium)\b'
        ]
        
        for pattern in promotional_patterns:
            if re.search(pattern, text_lower):
                marketing_score += 2
        
        # Check for utility patterns
        utility_patterns = [
            r'\b(?:confirmation|update|alert|notification|reminder)\b',
            r'\b(?:order|delivery|tracking|shipping|status)\b',
            r'\b(?:appointment|booking|schedule|reservation)\b',
            r'\b(?:password|security|verification|otp|code)\b'
        ]
        
        for pattern in utility_patterns:
            if re.search(pattern, text_lower):
                utility_score += 2
        
        # Determine classification
        if marketing_score > utility_score:
            category = "Marketing"
            reasoning = f"Content contains {marketing_score} marketing indicators vs {utility_score} utility indicators. "
            if marketing_score >= 3:
                reasoning += "Strong promotional language detected."
            else:
                reasoning += "Moderate promotional elements present."
        else:
            category = "Utility"
            reasoning = f"Content contains {utility_score} utility indicators vs {marketing_score} marketing indicators. "
            if utility_score >= 3:
                reasoning += "Clear utility/service-oriented content."
            else:
                reasoning += "Primarily informational or transactional content."
        
        return category, reasoning

    def generate_enhanced_marketing_version(self, text: str) -> str:
        """Generate enhanced marketing version with better engagement"""
        enhanced = text
        
        # Add conversational elements
        if not any(word in text.lower() for word in ['tap', 'click', 'reply', 'check']):
            enhanced += "\n\nTap below to check your exclusive offers! 🎁"
        
        # Add urgency if not present
        if not any(word in text.lower() for word in ['hurry', 'limited', 'last chance', 'act now']):
            enhanced += "\n\n⏰ Limited time only - don't miss out!"
        
        # Add personalization
        if 'you' not in text.lower() and 'your' not in text.lower():
            enhanced = enhanced.replace('our', 'your').replace('we', 'you')
        
        # Add emojis for engagement
        if 'lifestyle' in text.lower() or 'fashion' in text.lower():
            enhanced = enhanced.replace('.', ' ✨').replace('!', ' 🌟')
        elif 'sale' in text.lower() or 'offer' in text.lower():
            enhanced = enhanced.replace('.', ' 🛍️').replace('!', ' 💰')
        
        # Add Quick Reply buttons for engagement
        quick_reply_buttons = self.generate_quick_reply_buttons(text)
        enhanced += f"\n\n{quick_reply_buttons}"
        
        return enhanced

    def generate_quick_reply_buttons(self, text: str) -> str:
        """Generate 2 context-relevant Quick Reply buttons for enhanced engagement"""
        text_lower = text.lower()
        
        # Detect language (basic detection for common words)
        is_hindi = any(word in text for word in ['आप', 'हम', 'की', 'का', 'में', 'से', 'पर', 'के', 'और', 'या', 'नहीं', 'है', 'हैं', 'था', 'थी'])
        is_tamil = any(word in text for word in ['நீங்கள்', 'நாங்கள்', 'இந்த', 'அந்த', 'மற்றும்', 'அல்லது', 'இல்லை', 'உள்ளது', 'இருந்தது'])
        is_bengali = any(word in text for word in ['আপনি', 'আমরা', 'এই', 'সেই', 'এবং', 'অথবা', 'না', 'আছে', 'ছিল'])
        
        # Determine context and generate 2 relevant buttons
        if any(word in text_lower for word in ['offer', 'deal', 'sale', 'discount', 'promotion', 'flash sale', 'clearance']):
            if is_hindi:
                buttons = ["ऑफर देखें", "अभी खरीदें"]
            elif is_tamil:
                buttons = ["சலுகை பாருங்கள்", "இப்போது வாங்குங்கள்"]
            elif is_bengali:
                buttons = ["অফার দেখুন", "এখনই কিনুন"]
            else:
                buttons = ["View Offer", "Shop Now"]
                
        elif any(word in text_lower for word in ['reward', 'points', 'cashback', 'bonus', 'loyalty']):
            if is_hindi:
                buttons = ["बैलेंस चेक करें", "रिडीम करें"]
            elif is_tamil:
                buttons = ["பேலன்ஸ் பாருங்கள்", "பயன்படுத்துங்கள்"]
            elif is_bengali:
                buttons = ["ব্যালেন্স দেখুন", "রিডিম করুন"]
            else:
                buttons = ["Check Balance", "Redeem Now"]
                
        elif any(word in text_lower for word in ['travel', 'flight', 'ticket', 'booking', 'hotel', 'vacation']):
            if is_hindi:
                buttons = ["टिकट बुक करें", "छूट पाएं"]
            elif is_tamil:
                buttons = ["டிக்கட் புக்கு", "தள்ளுபடி பெறுங்கள்"]
            elif is_bengali:
                buttons = ["টিকিট বুক করুন", "ছাড় পান"]
            else:
                buttons = ["Book Tickets", "Get ₹600 Off"]
                
        elif any(word in text_lower for word in ['delivery', 'order', 'tracking', 'shipping', 'package', 'parcel']):
            if is_hindi:
                buttons = ["ऑर्डर ट्रैक करें", "मदद चाहिए"]
            elif is_tamil:
                buttons = ["ஆர்டர் ட்ராக்", "உதவி தேவை"]
            elif is_bengali:
                buttons = ["অর্ডার ট্র্যাক করুন", "সাহায্য চাই"]
            else:
                buttons = ["Track Order", "Need Help"]
                
        elif any(word in text_lower for word in ['bank', 'account', 'transaction', 'payment', 'credit', 'debit']):
            if is_hindi:
                buttons = ["विवरण देखें", "RM से संपर्क करें"]
            elif is_tamil:
                buttons = ["விவரங்கள் பாருங்கள்", "RM உடன் தொடர்பு"]
            elif is_bengali:
                buttons = ["বিস্তারিত দেখুন", "RM এর সাথে যোগাযোগ"]
            else:
                buttons = ["View Details", "Contact RM"]
                
        elif any(word in text_lower for word in ['feedback', 'review', 'rating', 'survey', 'opinion']):
            if is_hindi:
                buttons = ["फीडबैक दें", "हमसे बात करें"]
            elif is_tamil:
                buttons = ["கருத்து தெரிவிக்கவும்", "எங்களுடன் பேசுங்கள்"]
            elif is_bengali:
                buttons = ["মতামত দিন", "আমাদের সাথে কথা বলুন"]
            else:
                buttons = ["Give Feedback", "Talk to Us"]
                
        elif any(word in text_lower for word in ['appointment', 'booking', 'schedule', 'consultation', 'meeting']):
            if is_hindi:
                buttons = ["अपॉइंटमेंट बुक करें", "समय चुनें"]
            elif is_tamil:
                buttons = ["நேரம் புக்கு", "நேரம் தேர்வு"]
            elif is_bengali:
                buttons = ["অ্যাপয়েন্টমেন্ট বুক করুন", "সময় বেছে নিন"]
            else:
                buttons = ["Book Appointment", "Choose Time"]
                
        elif any(word in text_lower for word in ['product', 'collection', 'new', 'launch', 'arrival']):
            if is_hindi:
                buttons = ["प्रोडक्ट देखें", "अभी खरीदें"]
            elif is_tamil:
                buttons = ["ப்ரோடக்ட் பாருங்கள்", "இப்போது வாங்குங்கள்"]
            elif is_bengali:
                buttons = ["প্রোডাক্ট দেখুন", "এখনই কিনুন"]
            else:
                buttons = ["View Products", "Shop Now"]
                
        elif any(word in text_lower for word in ['event', 'webinar', 'workshop', 'seminar', 'conference']):
            if is_hindi:
                buttons = ["इवेंट में शामिल हों", "रजिस्टर करें"]
            elif is_tamil:
                buttons = ["நிகழ்வில் சேர்ங்கள்", "பதிவு செய்யுங்கள்"]
            elif is_bengali:
                buttons = ["ইভেন্টে যোগ দিন", "নিবন্ধন করুন"]
            else:
                buttons = ["Join Event", "Register Now"]
                
        elif any(word in text_lower for word in ['reminder', 'alert', 'notification', 'update']):
            if is_hindi:
                buttons = ["विवरण देखें", "कार्रवाई करें"]
            elif is_tamil:
                buttons = ["விவரங்கள் பாருங்கள்", "நடவடிக்கை எடுக்கவும்"]
            elif is_bengali:
                buttons = ["বিস্তারিত দেখুন", "কর্মপরিকল্পনা নিন"]
            else:
                buttons = ["View Details", "Take Action"]
                
        else:
            # Default buttons for general marketing/utility
            if is_hindi:
                buttons = ["और जानें", "संपर्क करें"]
            elif is_tamil:
                buttons = ["மேலும் அறியுங்கள்", "தொடர்பு கொள்ளுங்கள்"]
            elif is_bengali:
                buttons = ["আরও জানুন", "যোগাযোগ করুন"]
            else:
                buttons = ["Learn More", "Contact Us"]
        
        # Ensure buttons are within 25 character limit
        buttons = [btn[:25] for btn in buttons]
        
        # Format buttons as Quick Reply suggestions (exactly 2 buttons)
        button_text = "Quick Reply Buttons:\n"
        for i, button in enumerate(buttons[:2], 1):
            button_text += f"• {button}\n"
        
        return button_text

    def generate_nudge_variants(self, text: str, category: str) -> List[str]:
        """Generate 2-3 nudge variants for repeat templates"""
        variants = []
        
        if category == "Marketing":
            # Variant 1: Friendly reminder
            variant1 = f"Hey! Just a friendly reminder about your exclusive offer. {text.split('.')[0]}...\n\nStill interested? Tap to explore! 👆"
            
            # Variant 2: Personalized benefit
            variant2 = f"Your personalized benefits are waiting! {text.split('.')[0]}...\n\nThis offer was specially curated for you. Don't let it slip away! 🎯"
            
            # Variant 3: FOMO version
            variant3 = f"⏰ Last chance alert! {text.split('.')[0]}...\n\nOthers are already taking advantage. Will you miss out? Act now! 🚀"
            
        else:  # Utility
            # Variant 1: Gentle reminder
            variant1 = f"Gentle reminder: {text.split('.')[0]}...\n\nPlease take action when convenient. 📋"
            
            # Variant 2: Important update
            variant2 = f"Important update for you: {text.split('.')[0]}...\n\nThis requires your attention. ✅"
            
            # Variant 3: Status check
            variant3 = f"Status check: {text.split('.')[0]}...\n\nPlease confirm receipt and let us know if you need anything. 📞"
        
        variants = [variant1, variant2, variant3]
        return variants

    def generate_utility_compliant_version(self, text: str) -> str:
        """Convert marketing content to utility-compliant version"""
        # Remove promotional language
        utility_text = text
        
        # Replace promotional words with utility equivalents
        replacements = {
            'offer': 'update',
            'deal': 'information',
            'sale': 'notification',
            'discount': 'details',
            'promotion': 'status',
            'buy now': 'review',
            'shop now': 'check',
            'order now': 'confirm',
            'limited time': 'available',
            'exclusive': 'personal',
            'free': 'no charge',
            'bonus': 'additional',
            'reward': 'benefit',
            'cashback': 'refund',
            'referral': 'recommendation',
            'earn': 'receive',
            'save': 'receive',
            'win': 'receive',
            'contest': 'opportunity',
            'promo': 'update',
            'coupon': 'code',
            'voucher': 'code',
            'bundle': 'package',
            'premium': 'enhanced',
            'vip': 'priority',
            'exclusive access': 'priority access',
            'early access': 'priority access',
            'pre-order': 'advance order',
            'limited edition': 'special edition',
            'special offer': 'special update',
            'best price': 'current price',
            'lowest price': 'current price',
            'hot deal': 'current update',
            'amazing offer': 'current update',
            'incredible deal': 'current update',
            'don\'t miss out': 'please note',
            'act now': 'please review',
            'hurry': 'please review',
            'last chance': 'final notice',
            'final call': 'final notice',
            'urgent': 'important',
            'important': 'notable'
        }
        
        for old, new in replacements.items():
            utility_text = re.sub(r'\b' + re.escape(old) + r'\b', new, utility_text, flags=re.IGNORECASE)
        
        # Remove promotional CTAs
        utility_text = re.sub(r'\b(?:tap|click|reply|check)\s+(?:below|here|now)\b', 'review the information', utility_text, flags=re.IGNORECASE)
        utility_text = re.sub(r'\b(?:don\'t miss out|act now|hurry|last chance)\b', 'please review', utility_text, flags=re.IGNORECASE)
        
        # Add utility framing
        if not any(word in utility_text.lower() for word in ['update', 'notification', 'confirmation', 'reminder']):
            utility_text = f"Account Update: {utility_text}"
        
        # Ensure it's framed as informational
        if not utility_text.endswith(('.', '!', '?')):
            utility_text += "."
        
        return utility_text

def main():
    # Initialize analyzer
    analyzer = WhatsAppTemplateAnalyzer()
    
    # Header
    st.markdown('<h1 class="main-header">📱 WhatsApp Template Analyzer & Enhancer</h1>', unsafe_allow_html=True)
    
    # Sidebar for input options
    st.sidebar.title("📥 Input Options")
    input_method = st.sidebar.radio(
        "Choose input method:",
        ["Text Input", "File Upload"]
    )
    
    # Initialize session state
    if 'analysis_results' not in st.session_state:
        st.session_state.analysis_results = None
    
    # Input section
    if input_method == "Text Input":
        st.subheader("📝 Enter WhatsApp Template Content")
        template_text = st.text_area(
            "Paste your WhatsApp template content here (supports multiple languages):",
            height=150,
            placeholder="Enter your message content here..."
        )
        
        if st.button("🚀 Analyze Template", type="primary"):
            if template_text.strip():
                analyze_template(template_text, analyzer)
            else:
                st.error("Please enter some content to analyze.")
    
    else:  # File Upload
        st.subheader("📁 Upload File")
        uploaded_file = st.file_uploader(
            "Upload CSV/Excel file with message content:",
            type=['csv', 'xlsx', 'xls']
        )
        
        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                st.success(f"✅ File uploaded successfully! Found {len(df)} rows.")
                st.dataframe(df.head())
                
                # Let user select column
                if len(df.columns) > 0:
                    message_column = st.selectbox("Select column with message content:", df.columns)
                    
                    if st.button("🚀 Analyze All Templates", type="primary"):
                        results = []
                        for idx, row in df.iterrows():
                            text = str(row[message_column])
                            if text.strip() and text != 'nan':
                                result = analyze_single_template(text, analyzer)
                                result['row_index'] = idx
                                results.append(result)
                        
                        st.session_state.analysis_results = results
                        st.success(f"✅ Analyzed {len(results)} templates!")
                        
                        # Export results
                        export_results(results)
            except Exception as e:
                st.error(f"Error reading file: {str(e)}")
    
    # Display results if available
    if st.session_state.analysis_results is not None:
        if isinstance(st.session_state.analysis_results, list):
            # Multiple results from file upload
            display_multiple_results(st.session_state.analysis_results)
        else:
            # Single result from text input
            display_single_result(st.session_state.analysis_results)

def analyze_template(text: str, analyzer: WhatsAppTemplateAnalyzer):
    """Analyze a single template and store results"""
    category, reasoning = analyzer.classify_template(text)
    
    # Generate enhanced versions
    enhanced_marketing = ""
    if category == "Marketing":
        enhanced_marketing = analyzer.generate_enhanced_marketing_version(text)
    
    nudge_variants = analyzer.generate_nudge_variants(text, category)
    utility_compliant = analyzer.generate_utility_compliant_version(text)
    
    # Store results
    st.session_state.analysis_results = {
        'original_text': text,
        'category': category,
        'reasoning': reasoning,
        'enhanced_marketing': enhanced_marketing,
        'nudge_variants': nudge_variants,
        'utility_compliant': utility_compliant,
        'timestamp': datetime.now().isoformat()
    }

def analyze_single_template(text: str, analyzer: WhatsAppTemplateAnalyzer) -> Dict:
    """Analyze a single template and return results"""
    category, reasoning = analyzer.classify_template(text)
    
    # Generate enhanced versions
    enhanced_marketing = ""
    if category == "Marketing":
        enhanced_marketing = analyzer.generate_enhanced_marketing_version(text)
    
    nudge_variants = analyzer.generate_nudge_variants(text, category)
    utility_compliant = analyzer.generate_utility_compliant_version(text)
    
    return {
        'original_text': text,
        'category': category,
        'reasoning': reasoning,
        'enhanced_marketing': enhanced_marketing,
        'nudge_variants': nudge_variants,
        'utility_compliant': utility_compliant,
        'timestamp': datetime.now().isoformat()
    }

def display_single_result(result: Dict):
    """Display analysis results for a single template"""
    st.markdown('<h2 class="section-header">📊 Analysis Results</h2>', unsafe_allow_html=True)
    
    # Original text
    st.subheader("📝 Original Template")
    st.text_area("Original Content:", result['original_text'], height=100, disabled=True)
    
    # Classification
    st.markdown('<h3 class="section-header">🏷️ Classification</h3>', unsafe_allow_html=True)
    
    category_class = "marketing" if result['category'] == "Marketing" else "utility"
    st.markdown(f"""
    <div class="category-box {category_class}">
        <strong>Category:</strong> {result['category']}<br>
        <strong>Reasoning:</strong> {result['reasoning']}
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced Marketing Version
    if result['enhanced_marketing']:
        st.markdown('<h3 class="section-header">🚀 Enhanced Marketing Version</h3>', unsafe_allow_html=True)
        
        # Split the enhanced version to separate message from Quick Reply buttons
        enhanced_parts = result['enhanced_marketing'].split('\n\nQuick Reply Buttons:')
        
        if len(enhanced_parts) > 1:
            message_content = enhanced_parts[0]
            quick_reply_section = enhanced_parts[1]
            
            # Display the message content
            st.markdown(f"""
            <div class="enhanced-version">
                {message_content}
            </div>
            """, unsafe_allow_html=True)
            
            # Display Quick Reply buttons in a styled format
            st.markdown('<h4>🎯 Quick Reply Buttons (2 buttons, Max 25 chars each):</h4>', unsafe_allow_html=True)
            
            # Extract button text from the quick reply section
            button_lines = quick_reply_section.strip().split('\n')
            buttons_html = ""
            for line in button_lines:
                if line.startswith('• '):
                    button_text = line[2:]  # Remove the bullet point
                    buttons_html += f'<span class="quick-reply-button">{button_text}</span>'
            
            st.markdown(f"""
            <div class="quick-reply-buttons">
                {buttons_html}
            </div>
            """, unsafe_allow_html=True)
        else:
            # Fallback if no Quick Reply buttons found
            st.markdown(f"""
            <div class="enhanced-version">
                {result['enhanced_marketing']}
            </div>
            """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📋 Copy Enhanced Version", key="copy_enhanced"):
                pyperclip.copy(result['enhanced_marketing'])
                st.success("Copied to clipboard!")
        
        with col2:
            if st.button("📥 Export Enhanced Version", key="export_enhanced"):
                export_single_version("Enhanced Marketing Version", result['enhanced_marketing'])
    
    # Nudge Variants
    st.markdown('<h3 class="section-header">🔄 Nudge Variants</h3>', unsafe_allow_html=True)
    
    for i, variant in enumerate(result['nudge_variants'], 1):
        st.markdown(f"""
        <div class="nudge-variant">
            <strong>Variant {i}:</strong><br>
            {variant}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button(f"📋 Copy Variant {i}", key=f"copy_variant_{i}"):
                pyperclip.copy(variant)
                st.success("Copied to clipboard!")
        
        with col2:
            if st.button(f"📥 Export Variant {i}", key=f"export_variant_{i}"):
                export_single_version(f"Nudge Variant {i}", variant)
    
    # Utility Compliant Version
    st.markdown('<h3 class="section-header">✅ Utility-Compliant Version</h3>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="utility-compliant">
        <strong>Category:</strong> Utility<br>
        <strong>Explanation:</strong> Restructured to qualify under Meta Utility policy<br><br>
        <strong>Final Copy:</strong><br>
        {result['utility_compliant']}
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📋 Copy Utility Version", key="copy_utility"):
            pyperclip.copy(result['utility_compliant'])
            st.success("Copied to clipboard!")
    
    with col2:
        if st.button("📥 Export Utility Version", key="export_utility"):
            export_single_version("Utility-Compliant Version", result['utility_compliant'])
    
    # Export all results
    st.markdown('<h3 class="section-header">📤 Export All Results</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📋 Copy All as JSON", key="copy_all_json"):
            json_str = json.dumps(result, indent=2, ensure_ascii=False)
            pyperclip.copy(json_str)
            st.success("Copied to clipboard!")
    
    with col2:
        if st.button("📥 Download All as JSON", key="download_all_json"):
            export_all_results([result])

def display_multiple_results(results: List[Dict]):
    """Display analysis results for multiple templates"""
    st.markdown('<h2 class="section-header">📊 Batch Analysis Results</h2>', unsafe_allow_html=True)
    
    # Summary statistics
    categories = [r['category'] for r in results]
    marketing_count = categories.count('Marketing')
    utility_count = categories.count('Utility')
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Templates", len(results))
    with col2:
        st.metric("Marketing", marketing_count)
    with col3:
        st.metric("Utility", utility_count)
    
    # Display individual results
    for i, result in enumerate(results):
        with st.expander(f"Template {i+1} - {result['category']} (Row {result.get('row_index', i+1)})"):
            display_single_result(result)
    
    # Export all results
    st.markdown('<h3 class="section-header">📤 Export All Results</h3>', unsafe_allow_html=True)
    export_results(results)

def export_single_version(version_name: str, content: str):
    """Export a single version to clipboard and download"""
    # Create download data
    download_data = {
        'version_name': version_name,
        'content': content,
        'timestamp': datetime.now().isoformat()
    }
    
    json_str = json.dumps(download_data, indent=2, ensure_ascii=False)
    
    st.download_button(
        label=f"📥 Download {version_name}",
        data=json_str,
        file_name=f"{version_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

def export_all_results(results: List[Dict]):
    """Export all results as JSON"""
    export_data = {
        'analysis_results': results,
        'export_timestamp': datetime.now().isoformat(),
        'total_templates': len(results),
        'summary': {
            'marketing_count': sum(1 for r in results if r['category'] == 'Marketing'),
            'utility_count': sum(1 for r in results if r['category'] == 'Utility')
        }
    }
    
    json_str = json.dumps(export_data, indent=2, ensure_ascii=False)
    
    st.download_button(
        label="📥 Download All Results",
        data=json_str,
        file_name=f"whatsapp_template_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
        mime="application/json"
    )

def export_results(results: List[Dict]):
    """Export results with options"""
    st.markdown('<h3 class="section-header">📤 Export Options</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📋 Copy All as JSON"):
            json_str = json.dumps(results, indent=2, ensure_ascii=False)
            pyperclip.copy(json_str)
            st.success("Copied to clipboard!")
    
    with col2:
        export_all_results(results)

if __name__ == "__main__":
    main() 