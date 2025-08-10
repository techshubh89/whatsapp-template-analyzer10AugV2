import streamlit as st
import pandas as pd
import json
import re
from typing import Dict, List, Tuple, Optional, Any
import pyperclip
from datetime import datetime
import io
from urllib.parse import urlparse, urljoin
import hashlib

class EnhancedWhatsAppAnalyzer:
    def __init__(self):
        # Marketing keywords and patterns
        self.marketing_keywords = [
            'offer', 'discount', 'sale', 'deal', 'promotion', 'limited time', 'exclusive',
            'buy now', 'shop now', 'order now', 'get started', 'sign up', 'subscribe',
            'free trial', 'special price', 'flash sale', 'clearance', 'bonus', 'reward',
            'cashback', 'referral', 'invite', 'earn', 'save', 'win', 'contest',
            'promo', 'coupon', 'voucher', 'bundle', 'package', 'premium', 'upgrade',
            'vip', 'exclusive access', 'early access', 'pre-order',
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
        
        # Risk flags for policy compliance
        self.risk_flags = [
            'mixed_intent', 'unsupported_claims', 'missing_opt_out', 
            'link_without_domain', 'over_button_limit', 'spammy_urgency', 
            'sensitive_category'
        ]

    def detect_variables(self, text: str) -> List[str]:
        """Detect all variables in {{var}} format and deduplicate them"""
        variable_pattern = r'\{\{([^}]+)\}\}'
        variables = re.findall(variable_pattern, text)
        return list(set(variables))  # Remove duplicates

    def classify_template(self, text: str) -> Dict[str, Any]:
        """Classify template as Marketing or Utility with confidence and reasoning"""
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
        
        # Calculate confidence
        total_score = marketing_score + utility_score
        if total_score == 0:
            confidence = 0.5
        else:
            confidence = max(marketing_score, utility_score) / total_score
        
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
        
        return {
            "type": category,
            "confidence": round(confidence, 2),
            "reasoning": reasoning,
            "marketing_score": marketing_score,
            "utility_score": utility_score
        }

    def check_policy_compliance(self, text: str, buttons: List[str], category: str) -> Dict[str, Any]:
        """Check policy compliance for Marketing templates"""
        risk_flags = []
        
        if category != "Marketing":
            return {"compliant": True, "risk_flags": [], "issues": []}
        
        issues = []
        
        # Check body length
        if len(text) > 1024:
            issues.append("Body exceeds 1024 character limit")
            risk_flags.append("over_button_limit")
        
        # Check button limits
        if len(buttons) > 2:
            issues.append("More than 2 CTA buttons detected")
            risk_flags.append("over_button_limit")
        
        # Check for STOP opt-out
        if "stop" not in text.lower() and "unsubscribe" not in text.lower():
            issues.append("Missing STOP opt-out instruction")
            risk_flags.append("missing_opt_out")
        
        # Check for mixed intent
        if self._has_mixed_intent(text):
            issues.append("Mixed intent detected")
            risk_flags.append("mixed_intent")
        
        # Check for unsupported claims
        if self._has_unsupported_claims(text):
            issues.append("Unsupported claims detected")
            risk_flags.append("unsupported_claims")
        
        # Check for spammy urgency
        if self._has_spammy_urgency(text):
            issues.append("Spammy urgency language detected")
            risk_flags.append("spammy_urgency")
        
        # Check for sensitive categories
        if self._has_sensitive_category(text):
            issues.append("Sensitive category content detected")
            risk_flags.append("sensitive_category")
        
        return {
            "compliant": len(issues) == 0,
            "risk_flags": list(set(risk_flags)),
            "issues": issues
        }

    def _has_mixed_intent(self, text: str) -> bool:
        """Check if text has mixed marketing and utility intent"""
        text_lower = text.lower()
        marketing_indicators = sum(1 for keyword in self.marketing_keywords if keyword in text_lower)
        utility_indicators = sum(1 for keyword in self.utility_keywords if keyword in text_lower)
        return marketing_indicators > 0 and utility_indicators > 0 and abs(marketing_indicators - utility_indicators) <= 2

    def _has_unsupported_claims(self, text: str) -> bool:
        """Check for unsupported marketing claims"""
        unsupported_patterns = [
            r'\b(?:best|number one|top|leading|most popular)\b',
            r'\b(?:guaranteed|promise|assure|certain)\b',
            r'\b(?:100%|completely|absolutely|totally)\b'
        ]
        return any(re.search(pattern, text.lower()) for pattern in unsupported_patterns)

    def _has_spammy_urgency(self, text: str) -> bool:
        """Check for spammy urgency language"""
        urgency_patterns = [
            r'\b(?:act now|hurry|last chance|final call|urgent|important)\b',
            r'\b(?:don\'t miss|limited time|expires|deadline)\b'
        ]
        return any(re.search(pattern, text.lower()) for pattern in urgency_patterns)

    def _has_sensitive_category(self, text: str) -> bool:
        """Check for sensitive category content"""
        sensitive_patterns = [
            r'\b(?:gambling|casino|betting|lottery)\b',
            r'\b(?:alcohol|beer|wine|spirits)\b',
            r'\b(?:tobacco|cigarettes|smoking)\b',
            r'\b(?:pharmaceuticals|medication|prescription)\b'
        ]
        return any(re.search(pattern, text.lower()) for pattern in sensitive_patterns)

    def generate_enhanced_marketing_variants(self, text: str, brand_context: Dict[str, str] = None) -> List[Dict[str, str]]:
        """Generate 2-3 enhanced marketing variants"""
        variants = []
        
        # Variant 1: Value-focused lead
        variant1 = self._create_value_focused_variant(text, brand_context)
        variants.append({
            "name": "Value-Focused Lead",
            "content": variant1,
            "description": "Leads with clear value proposition in first 18 words"
        })
        
        # Variant 2: Personalization-focused
        variant2 = self._create_personalization_variant(text, brand_context)
        variants.append({
            "name": "Personalization-Focused",
            "content": variant2,
            "description": "Emphasizes personal connection and customization"
        })
        
        # Variant 3: Action-oriented
        variant3 = self._create_action_variant(text, brand_context)
        variants.append({
            "name": "Action-Oriented",
            "content": variant3,
            "description": "Clear call-to-action with urgency and benefits"
        })
        
        return variants

    def _create_value_focused_variant(self, text: str, brand_context: Dict[str, str] = None) -> str:
        """Create value-focused variant with strong opening"""
        # Extract key benefits and create compelling opening
        benefits = self._extract_benefits(text)
        if benefits:
            opening = f"🎯 {benefits[0]} - "
        else:
            opening = "🎯 Exclusive offer for you - "
        
        # Ensure opening is ≤18 words
        words = opening.split()
        if len(words) > 18:
            opening = " ".join(words[:18]) + "..."
        
        # Add rest of content with improvements
        improved_content = self._improve_content(text)
        
        # Add quick replies
        quick_replies = self._generate_quick_replies(improved_content)
        
        # Add footer
        footer = "\n\nReply 'STOP' to unsubscribe"
        
        return opening + improved_content + quick_replies + footer

    def _create_personalization_variant(self, text: str, brand_context: Dict[str, str] = None) -> str:
        """Create personalization-focused variant"""
        # Add personalization elements
        if brand_context and 'target_audience' in brand_context:
            personalization = f"Hey {brand_context['target_audience']}! "
        else:
            personalization = "Hey there! "
        
        # Improve content with personal touch
        improved_content = self._improve_content(text)
        
        # Add quick replies
        quick_replies = self._generate_quick_replies(improved_content)
        
        # Add footer
        footer = "\n\nReply 'STOP' to unsubscribe"
        
        return personalization + improved_content + quick_replies + footer

    def _create_action_variant(self, text: str, brand_context: Dict[str, str] = None) -> str:
        """Create action-oriented variant"""
        # Create action-focused opening
        action_opening = "🚀 Ready to take action? "
        
        # Improve content with clear CTAs
        improved_content = self._improve_content(text)
        
        # Add quick replies
        quick_replies = self._generate_quick_replies(improved_content)
        
        # Add footer
        footer = "\n\nReply 'STOP' to unsubscribe"
        
        return action_opening + improved_content + quick_replies + footer

    def _extract_benefits(self, text: str) -> List[str]:
        """Extract key benefits from text"""
        benefit_patterns = [
            r'\b(?:save|earn|get|win|receive|enjoy|experience)\b',
            r'\b(?:discount|offer|deal|promotion|bonus|reward)\b',
            r'\b(?:free|trial|exclusive|vip|premium)\b'
        ]
        
        benefits = []
        for pattern in benefit_patterns:
            matches = re.findall(pattern, text.lower())
            benefits.extend(matches)
        
        return list(set(benefits))[:3]  # Top 3 unique benefits

    def _improve_content(self, text: str) -> str:
        """Improve content quality and readability"""
        # Remove excessive punctuation
        text = re.sub(r'[!]{2,}', '!', text)
        text = re.sub(r'[?]{2,}', '?', text)
        
        # Improve sentence structure
        sentences = text.split('.')
        improved_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence:
                # Capitalize first letter
                if sentence and sentence[0].islower():
                    sentence = sentence[0].upper() + sentence[1:]
                improved_sentences.append(sentence)
        
        return '. '.join(improved_sentences)

    def _generate_quick_replies(self, text: str) -> str:
        """Generate quick reply suggestions"""
        quick_replies = [
            "Yes, I'm interested! 👍",
            "Tell me more 📚",
            "Maybe later ⏰"
        ]
        
        # Add context-specific quick replies
        if any(word in text.lower() for word in ['discount', 'offer', 'deal']):
            quick_replies.insert(0, "Show me the offer! 🎁")
        
        if any(word in text.lower() for word in ['free', 'trial']):
            quick_replies.insert(0, "Start free trial 🚀")
        
        # Format quick replies
        formatted_replies = "\n\nQuick replies:\n"
        for i, reply in enumerate(quick_replies[:3], 1):
            formatted_replies += f"{i}. {reply}\n"
        
        return formatted_replies

    def generate_24h_strategy(self, text: str, category: str) -> Dict[str, Any]:
        """Generate 24-hour window strategy"""
        if category != "Marketing":
            return {
                "inside_24h": None,
                "reopen_after_24h": None
            }
        
        # Inside 24h: respectful reminder
        inside_24h = self._create_24h_reminder(text)
        
        # After 24h: compliant re-open template
        reopen_after_24h = self._create_reopen_template(text)
        
        return {
            "inside_24h": inside_24h,
            "reopen_after_24h": reopen_after_24h
        }

    def _create_24h_reminder(self, text: str) -> str:
        """Create respectful reminder for inside 24h"""
        reminder = "⏰ Just a friendly reminder about our special offer! "
        
        # Extract key benefit
        benefits = self._extract_benefits(text)
        if benefits:
            reminder += f"Don't miss out on {benefits[0]}! "
        
        reminder += "Still interested?\n\n"
        reminder += "Quick replies:\n"
        reminder += "1. Yes, still interested! 👍\n"
        reminder += "2. Maybe later ⏰\n"
        reminder += "3. Not interested ❌\n\n"
        reminder += "Reply 'STOP' to unsubscribe"
        
        return reminder

    def _create_reopen_template(self, text: str) -> str:
        """Create compliant re-open template after 24h"""
        reopen = "🌟 New opportunity just for you! "
        
        # Create fresh angle
        reopen += "We have something special that might interest you. "
        reopen += "Would you like to hear about it?\n\n"
        reopen += "Quick replies:\n"
        reopen += "1. Yes, tell me more! 📚\n"
        reopen += "2. Maybe later ⏰\n"
        reopen += "3. Not interested ❌\n\n"
        reopen += "Reply 'STOP' to unsubscribe"
        
        return reopen

    def create_frame_preview(self, text: str, frame_image_url: str = None, 
                           gupshup_logo_url: str = None, hero_cards: List[Dict] = None) -> Dict[str, Any]:
        """Create frame preview object for WhatsApp-style frame"""
        
        # Extract top badge text (catchy line)
        top_badge_text = self._extract_top_badge(text)
        
        # Extract subhead text (timing/benefit cue)
        subhead_text = self._extract_subhead(text)
        
        # Create body lines (2-4 short lines)
        body_lines = self._extract_body_lines(text)
        
        # Extract primary button label
        primary_button_label = self._extract_button_label(text)
        
        return {
            "frame_image_url": frame_image_url,
            "overlay_logo_url": gupshup_logo_url,
            "top_badge_text": top_badge_text,
            "subhead_text": subhead_text,
            "hero_cards": hero_cards or [],
            "body_lines": body_lines,
            "unsubscribe_line": "Reply with 'STOP' to unsubscribe",
            "primary_button_label": primary_button_label
        }

    def _extract_top_badge(self, text: str) -> str:
        """Extract catchy line for top badge"""
        # Look for promotional language
        catchy_patterns = [
            r'\b(?:exclusive|special|limited|amazing|incredible)\b',
            r'\b(?:offer|deal|discount|sale|promotion)\b',
            r'\b(?:free|trial|bonus|reward|bonus)\b'
        ]
        
        for pattern in catchy_patterns:
            matches = re.findall(pattern, text.lower())
            if matches:
                return f"{matches[0].title()} Offer!"
        
        return "Special Offer!"

    def _extract_subhead(self, text: str) -> str:
        """Extract timing/benefit cue for subhead"""
        # Look for timing or benefit cues
        timing_patterns = [
            r'\b(?:limited time|hurry|act now|don\'t miss)\b',
            r'\b(?:today only|this week|flash sale)\b'
        ]
        
        benefit_patterns = [
            r'\b(?:save|earn|get|win|receive)\b',
            r'\b(?:discount|off|free|bonus)\b'
        ]
        
        for pattern in timing_patterns:
            matches = re.findall(pattern, text.lower())
            if matches:
                return f"{matches[0].title()}"
        
        for pattern in benefit_patterns:
            matches = re.findall(pattern, text.lower())
            if matches:
                return f"{matches[0].title()} Available"
        
        return "Limited Time"

    def _extract_body_lines(self, text: str) -> List[str]:
        """Extract 2-4 short lines for body"""
        # Split into sentences and clean up
        sentences = re.split(r'[.!?]+', text)
        clean_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence and len(sentence) > 10:
                # Clean up sentence
                sentence = re.sub(r'\s+', ' ', sentence)
                if len(sentence) <= 60:  # Keep reasonable length
                    clean_sentences.append(sentence)
        
        # Take up to 4 lines
        body_lines = clean_sentences[:4]
        
        # If not enough content, create generic lines
        if len(body_lines) < 2:
            body_lines = [
                "Discover amazing offers just for you!",
                "Don't miss out on exclusive deals."
            ]
        
        return body_lines

    def _extract_button_label(self, text: str) -> str:
        """Extract primary button label"""
        # Look for action words
        action_patterns = [
            r'\b(?:get|buy|shop|order|download|sign up|subscribe)\b',
            r'\b(?:learn more|find out|discover|explore)\b',
            r'\b(?:start|begin|try|test)\b'
        ]
        
        for pattern in action_patterns:
            matches = re.findall(pattern, text.lower())
            if matches:
                return f"{matches[0].title()} Now"
        
        return "Learn More"

    def calculate_engagement_score(self, text: str, category: str, 
                                 has_variables: bool, has_quick_replies: bool) -> Dict[str, Any]:
        """Calculate overall engagement score (0-100) with factor breakdown"""
        
        # Factor weights
        weights = {
            'clarity': 0.25,
            'relevance': 0.20,
            'urgency': 0.15,
            'interactivity': 0.20,
            'personalization': 0.15,
            'trust': 0.05
        }
        
        # Calculate individual factor scores
        clarity_score = self._calculate_clarity_score(text)
        relevance_score = self._calculate_relevance_score(text, category)
        urgency_score = self._calculate_urgency_score(text)
        interactivity_score = self._calculate_interactivity_score(text, has_quick_replies)
        personalization_score = self._calculate_personalization_score(text, has_variables)
        trust_score = self._calculate_trust_score(text)
        
        # Calculate weighted overall score
        overall_score = (
            clarity_score * weights['clarity'] +
            relevance_score * weights['relevance'] +
            urgency_score * weights['urgency'] +
            interactivity_score * weights['interactivity'] +
            personalization_score * weights['personalization'] +
            trust_score * weights['trust']
        )
        
        return {
            "overall_score": round(overall_score, 1),
            "factors": {
                "clarity": round(clarity_score, 1),
                "relevance": round(relevance_score, 1),
                "urgency": round(urgency_score, 1),
                "interactivity": round(interactivity_score, 1),
                "personalization": round(personalization_score, 1),
                "trust": round(trust_score, 1)
            }
        }

    def _calculate_clarity_score(self, text: str) -> float:
        """Calculate clarity score (0-100)"""
        # Check sentence length, readability, structure
        sentences = re.split(r'[.!?]+', text)
        avg_sentence_length = sum(len(s.split()) for s in sentences if s.strip()) / max(len(sentences), 1)
        
        # Penalize very long or very short sentences
        if avg_sentence_length <= 5 or avg_sentence_length >= 25:
            return 60
        elif 8 <= avg_sentence_length <= 15:
            return 90
        else:
            return 75

    def _calculate_relevance_score(self, text: str, category: str) -> float:
        """Calculate relevance score (0-100)"""
        # Check if content matches category
        if category == "Marketing":
            marketing_indicators = sum(1 for keyword in self.marketing_keywords if keyword in text.lower())
            return min(100, marketing_indicators * 20)
        else:
            utility_indicators = sum(1 for keyword in self.utility_keywords if keyword in text.lower())
            return min(100, utility_indicators * 20)

    def _calculate_urgency_score(self, text: str) -> float:
        """Calculate urgency score (0-100)"""
        urgency_words = ['hurry', 'limited time', 'act now', 'don\'t miss', 'last chance']
        urgency_count = sum(1 for word in urgency_words if word in text.lower())
        
        # Moderate urgency is better than none or excessive
        if urgency_count == 0:
            return 40
        elif urgency_count == 1:
            return 80
        elif urgency_count == 2:
            return 70
        else:
            return 50  # Too much urgency can be spammy

    def _calculate_interactivity_score(self, text: str, has_quick_replies: bool) -> float:
        """Calculate interactivity score (0-100)"""
        score = 50  # Base score
        
        # Check for questions
        if '?' in text:
            score += 20
        
        # Check for quick replies
        if has_quick_replies:
            score += 30
        
        return min(100, score)

    def _calculate_personalization_score(self, text: str, has_variables: bool) -> float:
        """Calculate personalization score (0-100)"""
        score = 30  # Base score
        
        # Check for variables
        if has_variables:
            score += 40
        
        # Check for personal language
        personal_words = ['you', 'your', 'personal', 'custom', 'tailored']
        personal_count = sum(1 for word in personal_words if word in text.lower())
        score += min(30, personal_count * 10)
        
        return min(100, score)

    def _calculate_trust_score(self, text: str) -> float:
        """Calculate trust score (0-100)"""
        score = 70  # Base score
        
        # Check for trust indicators
        trust_words = ['guaranteed', 'secure', 'safe', 'trusted', 'verified']
        trust_count = sum(1 for word in trust_words if word in text.lower())
        score += min(20, trust_count * 10)
        
        # Check for spam indicators
        spam_words = ['act now', 'limited time', 'hurry', 'don\'t miss']
        spam_count = sum(1 for word in spam_words if word in text.lower())
        score -= min(20, spam_count * 5)
        
        return max(0, min(100, score))

    def analyze_template_comprehensive(self, raw_template: str, brand_context: Dict[str, str] = None,
                                    variables: List[str] = None, frame_image_url: str = None,
                                    gupshup_logo_url: str = None, hero_cards: List[Dict] = None) -> Dict[str, Any]:
        """Comprehensive template analysis with all features"""
        
        # Detect variables
        detected_variables = self.detect_variables(raw_template)
        
        # Classify template
        classification = self.classify_template(raw_template)
        
        # Check policy compliance
        buttons = self._extract_buttons(raw_template)
        policy_check = self.check_policy_compliance(raw_template, buttons, classification["type"])
        
        # Generate enhanced variants (for Marketing only)
        enhanced_variants = []
        if classification["type"] == "Marketing":
            enhanced_variants = self.generate_enhanced_marketing_variants(raw_template, brand_context)
        
        # Generate 24h strategy
        strategy_24h = self.generate_24h_strategy(raw_template, classification["type"])
        
        # Create frame preview
        frame_preview = self.create_frame_preview(raw_template, frame_image_url, gupshup_logo_url, hero_cards)
        
        # Calculate engagement score
        engagement_score = self.calculate_engagement_score(
            raw_template, 
            classification["type"], 
            len(detected_variables) > 0,
            len(buttons) > 0
        )
        
        return {
            "variables": detected_variables,
            "classification": classification,
            "policy_check": policy_check,
            "enhanced_variants": enhanced_variants,
            "strategy_24h": strategy_24h,
            "frame_preview": frame_preview,
            "engagement_score": engagement_score,
            "raw_template": raw_template,
            "brand_context": brand_context,
            "frame_image_url": frame_image_url,
            "gupshup_logo_url": gupshup_logo_url,
            "hero_cards": hero_cards
        }

    def _extract_buttons(self, text: str) -> List[str]:
        """Extract button text from template"""
        # Simple button extraction - can be enhanced
        button_patterns = [
            r'\[([^\]]+)\]',  # [Button Text]
            r'Button:\s*([^\n]+)',  # Button: Text
            r'CTA:\s*([^\n]+)'  # CTA: Text
        ]
        
        buttons = []
        for pattern in button_patterns:
            matches = re.findall(pattern, text)
            buttons.extend(matches)
        
        return buttons[:3]  # Limit to 3 buttons

    def format_utm_url(self, url: str, campaign_slug: str) -> str:
        """Format URL with UTM parameters for marketing compliance"""
        if not url:
            return url
        
        # Parse existing URL
        parsed = urlparse(url)
        
        # Add UTM parameters
        utm_params = {
            'utm_source': 'wa',
            'utm_medium': 'marketing',
            'utm_campaign': campaign_slug
        }
        
        # Build query string
        query_parts = []
        if parsed.query:
            query_parts.append(parsed.query)
        
        for key, value in utm_params.items():
            query_parts.append(f"{key}={value}")
        
        query_string = '&'.join(query_parts)
        
        # Reconstruct URL
        new_url = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
        if query_string:
            new_url += f"?{query_string}"
        if parsed.fragment:
            new_url += f"#{parsed.fragment}"
        
        return new_url

    def generate_campaign_slug(self, text: str, brand_name: str = None) -> str:
        """Generate campaign slug from text and brand"""
        # Extract key words
        key_words = []
        
        # Look for promotional words
        promo_words = ['offer', 'deal', 'discount', 'sale', 'promotion', 'campaign']
        for word in promo_words:
            if word in text.lower():
                key_words.append(word)
        
        # Look for product/service words
        product_words = ['product', 'service', 'app', 'tool', 'platform']
        for word in product_words:
            if word in text.lower():
                key_words.append(word)
        
        # If no key words found, use generic
        if not key_words:
            key_words = ['campaign']
        
        # Create slug
        if brand_name:
            slug = f"{brand_name.lower().replace(' ', '-')}-{key_words[0]}"
        else:
            slug = f"wa-{key_words[0]}"
        
        # Clean slug
        slug = re.sub(r'[^a-z0-9-]', '', slug)
        return slug
