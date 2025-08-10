#!/usr/bin/env python3
"""
Test script for WhatsApp Template Analyzer
"""

from app import WhatsAppTemplateAnalyzer

def test_analyzer():
    """Test the analyzer with sample templates"""
    
    analyzer = WhatsAppTemplateAnalyzer()
    
    # Test templates
    test_templates = [
        "🎉 Exclusive offer just for you! Get 50% off on all products. Limited time only - don't miss out! Shop now!",
        "Your order #12345 has been confirmed and will be delivered on 15th August. Track your package here.",
        "Hi! We noticed you haven't completed your purchase. Complete your order now and get free shipping!",
        "Your appointment with Dr. Smith has been scheduled for tomorrow at 2 PM. Please arrive 10 minutes early.",
        "🔥 Flash sale alert! Everything must go! Up to 70% off. Hurry, this won't last long!",
        "Your password has been successfully reset. If you didn't request this change, please contact support immediately."
    ]
    
    print("🧪 Testing WhatsApp Template Analyzer\n")
    print("=" * 60)
    
    for i, template in enumerate(test_templates, 1):
        print(f"\n📝 Template {i}:")
        print(f"Original: {template}")
        
        # Classify
        category, reasoning = analyzer.classify_template(template)
        print(f"Category: {category}")
        print(f"Reasoning: {reasoning}")
        
        # Generate enhanced marketing version if applicable
        if category == "Marketing":
            enhanced = analyzer.generate_enhanced_marketing_version(template)
            print(f"Enhanced: {enhanced}")
        
        # Generate nudge variants
        nudge_variants = analyzer.generate_nudge_variants(template, category)
        print(f"Nudge Variants: {len(nudge_variants)} generated")
        
        # Generate utility compliant version
        utility_compliant = analyzer.generate_utility_compliant_version(template)
        print(f"Utility Compliant: {utility_compliant}")
        
        print("-" * 60)
    
    print("\n✅ Test completed successfully!")

if __name__ == "__main__":
    test_analyzer() 