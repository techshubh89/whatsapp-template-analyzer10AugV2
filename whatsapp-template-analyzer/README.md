# 📱 WhatsApp Template Analyzer & Enhancer

A comprehensive dashboard for analyzing and enhancing WhatsApp Business API templates. This tool automatically categorizes templates, generates enhanced versions for better engagement, creates nudge variants, and converts marketing content to utility-compliant versions.

## 🚀 Features

### 📊 Automatic Classification
- **Marketing vs Utility Detection**: Uses Meta's Developer Guidelines for classification
- **Smart Analysis**: Analyzes content patterns, keywords, and promotional language
- **Detailed Reasoning**: Provides clear explanations for classification decisions

### 🚀 Enhanced Marketing Versions
- **Engagement Optimization**: Rewrites content to create user intent to reply
- **Clear CTAs**: Adds compelling call-to-action buttons
- **WhatsApp-Native Tone**: Makes content conversational and platform-appropriate
- **Strategic Emoji Usage**: Adds emojis where tone permits

### 🔄 Nudge Variants (2-3 Suggestions)
- **Friendly Reminders**: Short, gentle follow-up messages
- **Personalized Benefits**: Tailored to user interests and behavior
- **FOMO Versions**: "Last chance" or urgency-driven variants
- **Context-Aware**: Adapts based on original content category

### ✅ Utility-Compliant Conversions
- **Meta Policy Compliance**: Restructures marketing content to meet Utility requirements
- **Promotional Language Removal**: Eliminates sales-driven language
- **Service Framing**: Repositions as account updates, confirmations, or notifications
- **Policy Explanation**: Clear reasoning for compliance changes

### 🌍 Multilingual Support
- **Multiple Languages**: Supports Hindi, Tamil, Bengali, and other languages
- **Language Preservation**: Maintains original language in all generated versions
- **Cultural Adaptation**: Considers language-specific engagement patterns

### 📤 Export & Sharing
- **JSON Export**: Complete analysis results in structured format
- **Copy-to-Clipboard**: Quick sharing of individual versions
- **Batch Processing**: Handle multiple templates via CSV/Excel upload
- **Timestamp Tracking**: All exports include creation timestamps

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or Download the Project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd whatsapp-template-analyzer
   
   # Or download and extract the ZIP file
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

4. **Access the Dashboard**
   - Open your web browser
   - Navigate to `http://localhost:8501`
   - The dashboard will load automatically

## 📖 Usage Guide

### Single Template Analysis

1. **Text Input Method**
   - Select "Text Input" in the sidebar
   - Paste your WhatsApp template content in the text area
   - Click "🚀 Analyze Template"
   - Review the classification and generated versions

2. **File Upload Method**
   - Select "File Upload" in the sidebar
   - Upload a CSV or Excel file with message content
   - Select the column containing your templates
   - Click "🚀 Analyze All Templates"
   - Review batch results

### Understanding the Results

#### 📊 Classification Section
- **Category**: Marketing or Utility
- **Reasoning**: Detailed explanation of classification decision
- **Visual Indicators**: Color-coded boxes for easy identification

#### 🚀 Enhanced Marketing Version
- **Engagement Optimized**: Better call-to-action and conversational tone
- **Copy Button**: One-click copying to clipboard
- **Export Option**: Download as JSON file

#### 🔄 Nudge Variants
- **Variant 1**: Friendly reminder format
- **Variant 2**: Personalized benefit focus
- **Variant 3**: FOMO or urgency-driven version
- **Individual Export**: Each variant can be copied or exported separately

#### ✅ Utility-Compliant Version
- **Policy Compliance**: Meets Meta's Utility requirements
- **Restructured Content**: Removes promotional language
- **Service Framing**: Positioned as informational updates

### 📤 Export Options

#### Individual Versions
- **Copy to Clipboard**: Quick sharing
- **Download JSON**: Structured data export
- **Timestamp Included**: Creation time tracking

#### Batch Results
- **Summary Statistics**: Marketing vs Utility counts
- **Complete Export**: All results in single JSON file
- **Row Mapping**: Links results to original file rows

## 📋 Supported File Formats

### Input Files
- **CSV**: Comma-separated values
- **Excel**: .xlsx and .xls formats
- **Text**: Direct input via text area

### Output Files
- **JSON**: Structured data with timestamps
- **Clipboard**: Direct copying for immediate use

## 🎯 Use Cases

### For Marketing Teams
- **Template Optimization**: Improve engagement rates
- **A/B Testing**: Generate multiple variants for testing
- **Policy Compliance**: Ensure templates meet platform guidelines
- **Batch Processing**: Analyze large template libraries

### For Developers
- **API Integration**: Structured JSON output for automation
- **Template Validation**: Pre-submission compliance checking
- **Multi-language Support**: Handle diverse content requirements

### For Business Users
- **Quick Analysis**: Instant classification and enhancement
- **Export Capabilities**: Easy sharing and documentation
- **User-Friendly Interface**: No technical expertise required

## 🔧 Technical Details

### Classification Algorithm
- **Keyword Analysis**: 50+ marketing and utility keywords
- **Pattern Matching**: Regex-based promotional language detection
- **Scoring System**: Weighted scoring for accurate classification
- **Context Awareness**: Considers message intent and structure

### Enhancement Engine
- **CTA Optimization**: Strategic call-to-action placement
- **Tone Adjustment**: WhatsApp-native conversational style
- **Emoji Integration**: Context-appropriate emoji usage
- **Personalization**: User-focused language adaptation

### Utility Conversion
- **Language Replacement**: 40+ promotional-to-utility word mappings
- **Structure Preservation**: Maintains original message flow
- **Policy Compliance**: Meets Meta's strict Utility requirements
- **Service Framing**: Repositions as informational content

## 🚨 Important Notes

### Meta Policy Compliance
- **Utility Requirements**: Strict guidelines for non-promotional content
- **Marketing Limitations**: Clear boundaries for promotional messaging
- **Template Approval**: All templates require Meta approval
- **Policy Updates**: Stay current with Meta's evolving guidelines

### Best Practices
- **Test Before Sending**: Always review generated content
- **Monitor Performance**: Track engagement rates for different versions
- **Regular Updates**: Keep template library current
- **Compliance Checking**: Verify policy adherence before submission

## 🤝 Contributing

We welcome contributions! Please feel free to:
- Report bugs or issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For questions, issues, or feature requests:
- Create an issue in the repository
- Contact the development team
- Check the documentation for common solutions

---

**Built with ❤️ for WhatsApp Business API users** 