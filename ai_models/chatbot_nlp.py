"""
KRISHI MITRA 360° - Multilingual AI Farming Chatbot & NLP Engine
Supports Kannada (ಕನ್ನಡ), English, and Hindi (हिंदी) agricultural queries.
"""

import re

# Comprehensive Multilingual Knowledge Base
KB = [
    {
        "intents": ["weather", "rain", "rain_forecast", "climate"],
        "keywords_kn": ["ಮಳೆ", "ಹವಾಮಾನ", "ಬಿಸಿಲು", "ಗಾಳಿ", "ಮೋಡ", "ತಾಪಮಾನ"],
        "keywords_en": ["weather", "rain", "forecast", "climate", "temperature", "cloud"],
        "keywords_hi": ["मौसम", "बारिश", "तापमान", "हवा", "बादल"],
        "response_kn": "ನಿಮ್ಮ ತಾಲೂಕಿನಲ್ಲಿ ಮುಂದಿನ 48 ಗಂಟೆಗಳಲ್ಲಿ ಸಾಧಾರಣ ಮೋಡ ಕವಿದ ವಾತಾವರಣ ಇರಲಿದೆ. ಕೃಷಿ ಸಲಹೆ: ಕೀಟನಾಶಕ ಸಿಂಪಡಿಸುವ ಮುನ್ನ ಮಳೆ ಬೀಳುವ ಲಕ್ಷಣಗಳನ್ನು ಗಮನಿಸಿ. ಲೈವ್ ಹವಾಮಾನ ಟ್ಯಾಬ್ ಪರಿಶೀಲಿಸಿ.",
        "response_en": "Partly cloudy with pleasant temperatures expected across southern Karnataka in the next 48 hours. Advisory: Postpone foliar pesticide sprays if rain probability exceeds 60%. Check the Live Weather tab for your district.",
        "response_hi": "अगले 48 घंटों में आंशिक रूप से बादल छाए रहने की संभावना है। सलाह: यदि बारिश की संभावना 60% से अधिक हो तो कीटनाशक का छिड़काव टालें। लाइव मौसम टैब देखें।"
    },
    {
        "intents": ["ragi_sowing", "ragi", "millet"],
        "keywords_kn": ["ರಾಗಿ", "ರಾಗಿ ಬಿತ್ತನೆ", "ರಾಗಿ ತಳಿ", "ರಾಗಿ ಗೊಬ್ಬರ"],
        "keywords_en": ["ragi", "finger millet", "sow ragi", "ragi variety"],
        "keywords_hi": ["रागी", "मडुआ", "रागी बुवाई", "रागी की किस्म"],
        "response_kn": "ರಾಗಿ ಬಿತ್ತನೆಗೆ ಜುಲೈ ಎರಡನೇ ವಾರದಿಂದ ಆಗಸ್ಟ್ ಮೊದಲ ವಾರ ಅತ್ಯಂತ ಸೂಕ್ತ (ಖಾರೀಫ್ ಹಂಗಾಮು). ಶಿಫಾರಸು ಮಾಡಿದ ತಳಿಗಳು: GPU-28, ML-365, ಇಂದಾಫ್-8. ಎಕರೆಗೆ 4 ಕೆಜಿ ಬಿತ್ತನೆ ಬೀಜ ಮತ್ತು 25 ಕೆಜಿ ಡಿಎಪಿ (DAP) ಸಾಲಿನ ಮೂಲಕ ನೀಡಬೇಕು.",
        "response_en": "Ideal Ragi sowing window is mid-July to first week of August (Kharif). Top UAS Bangalore recommended varieties: GPU-28, ML-365, Indaf-8. Seed rate: 4 kg/acre. Apply 25 kg DAP and 15 kg MOP at sowing.",
        "response_hi": "रागी की बुवाई के लिए जुलाई का दूसरा सप्ताह से अगस्त का पहला सप्ताह सबसे उपयुक्त है। उन्नत किस्में: GPU-28, ML-365। प्रति एकड़ 4 किलो बीज दर और बुवाई के समय 25 किलो डीएपी डालें।"
    },
    {
        "intents": ["paddy_disease", "rice_blast"],
        "keywords_kn": ["ಭತ್ತ", "ಬೆಂಕಿ ರೋಗ", "ಭತ್ತದ ರೋಗ", "ಭತ್ತದ ಕೀಟ"],
        "keywords_en": ["paddy", "rice blast", "rice disease", "paddy leaf"],
        "keywords_hi": ["धान", "चावल", "झुलसा रोग", "ब्लास्ट", "धान की बीमारी"],
        "response_kn": "ಭತ್ತದಲ್ಲಿ ಬೆಂಕಿ ರೋಗ (Rice Blast) ಕಂಡುಬಂದರೆ, ಟ್ರೈಸೈಕ್ಲಾಜೋಲ್ 75 WP (ಟ್ರೂಪರ್/ಬೀಮ್) 0.6 ಗ್ರಾಂ ಪ್ರತಿ ಲೀಟರ್ ನೀರಿಗೆ ಬೆರೆಸಿ ಸಿಂಪಡಿಸಿ. ಅಥವಾ ಸಾವಯವವಾಗಿ ಜೀವಾಮೃತ 10% ದ್ರಾವಣವನ್ನು ಸಿಂಪಡಿಸಿ.",
        "response_en": "If spindle-shaped lesions appear on paddy leaves, it indicates Rice Blast. Spray Tricyclazole 75 WP @ 0.6g/L water immediately. Avoid excessive urea application which increases disease severity.",
        "response_hi": "धान में झुलसा (ब्लास्ट) रोग दिखने पर ट्राईसाइक्लाजोल 75 WP को 0.6 ग्राम प्रति लीटर पानी में मिलाकर तुरंत छिड़काव करें। यूरिया का अधिक उपयोग न करें।"
    },
    {
        "intents": ["tomato_blight", "yellow_leaf"],
        "keywords_kn": ["ಟೊಮೇಟೊ", "ಹಳದಿ ಎಲೆ", "ಎಲೆ ಮುದುಡು", "ಅಂಗಮಾರಿ"],
        "keywords_en": ["tomato", "leaf yellow", "blight", "leaf curl"],
        "keywords_hi": ["टमाटर", "पीले पत्ते", "पत्ती मरोड़", "अंगमारी"],
        "response_kn": "ಟೊಮೇಟೊ ಎಲೆಗಳು ಹಳದಿಯಾಗುತ್ತಿದ್ದರೆ ಅಥವಾ ಕಂದು ಚುಕ್ಕೆಗಳಿದ್ದರೆ, ಅದು ಆರಂಭಿಕ ಅಂಗಮಾರಿ ರೋಗವಾಗಿರಬಹುದು. ಮ್ಯಾಂಕೋಜೆಬ್ 75 WP (2 ಗ್ರಾಂ/ಲೀ) ಅಥವಾ 10,000 ppm ಬೇವಿನ ಎಣ್ಣೆ (3 ಮಿ.ಲೀ/ಲೀ) ಸಿಂಪಡಿಸಿ. ನಮ್ಮ AI ಡಿಸೀಸ್ ಸ್ಕ್ಯಾನರ್‌ನಲ್ಲಿ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ತಕ್ಷಣ ಪರಿಶೀಲಿಸಿ.",
        "response_en": "Yellowing or brown concentric rings on tomato foliage usually indicates Early Blight. Spray Mancozeb 75 WP @ 2.0g/L or 5% Neem Seed Kernel Extract. Upload a photo into our AI Disease Scanner for instant visual diagnosis!",
        "response_hi": "टमाटर के पत्तों का पीला पड़ना या भूरे धब्बे पड़ना अगेती अंगमारी का संकेत है। मैंकोजेब 75 WP @ 2 ग्राम/लीटर या नीम तेल का छिड़काव करें। सटीक जांच के लिए हमारे AI डिजीज स्कैनर में फोटो अपलोड करें।"
    },
    {
        "intents": ["market_prices", "apmc", "mandi_rates"],
        "keywords_kn": ["ಮಾರುಕಟ್ಟೆ", "ದರ", "ಬೆಲೆ", "ಎಪಿಎಂಸಿ", "ಕ್ವಿಂಟಾಲ್"],
        "keywords_en": ["market", "price", "rate", "mandi", "apmc", "quintal"],
        "keywords_hi": ["मंडी", "भाव", "दाम", "बाजार", "एपीएमसी"],
        "response_kn": "ಇಂದಿನ ಕರ್ನಾಟಕ APMC ದರಗಳು: ರಾಗಿ ಕ್ವಿಂಟಾಲ್‌ಗೆ ₹3,850 - ₹4,400 (ಬೆಂಗಳೂರು/ಮಂಡ್ಯ), ಭತ್ತ ₹2,100 - ₹2,450, ಟೊಮೇಟೊ ₹1,600 - ₹2,400. ಪೂರ್ಣ ಜಿಲ್ಲಾವಾರು ಪಟ್ಟಿಗೆ 'Market Connect' ಮೆನು ನೋಡಿ.",
        "response_en": "Today's Karnataka APMC benchmark rates: Ragi ₹3,850 - ₹4,400/quintal (Yeshwanthpur/Mandya), Paddy ₹2,100 - ₹2,450, Tomato ₹1,600 - ₹2,400. Visit the 'Market Connect' tab for all live mandi comparisons.",
        "response_hi": "आज के कर्नाटक मंडी भाव: रागी ₹3,850 - ₹4,400/क्विंटल, धान ₹2,100 - ₹2,450, टमाटर ₹1,600 - ₹2,400 प्रति क्विंटल। सभी मंडियों की विस्तृत सूची 'मार्केट कनेक्ट' पेज पर उपलब्ध है।"
    },
    {
        "intents": ["fertilizer_dosage", "npk", "urea"],
        "keywords_kn": ["ಗೊಬ್ಬರ", "ಯೂರಿಯಾ", "ಡಿಎಪಿ", "ಪೊಟ್ಯಾಶ್", "ಎನ್‌ಪಿಕೆ"],
        "keywords_en": ["fertilizer", "urea", "dap", "potash", "npk", "manure"],
        "keywords_hi": ["खाद", "उर्वरक", "यूरिया", "डीएपी", "पोटाश"],
        "response_kn": "ಸಮಗ್ರ ಪೋಷಕಾಂಶ ನಿರ್ವಹಣೆಗಾಗಿ ಪ್ರತಿ ಎಕರೆಗೆ 4 ಟನ್ ಕೊಟ್ಟಿಗೆ ಗೊಬ್ಬರ (FYM) ಭೂಮಿ ಹದ ಮಾಡುವಾಗ ಹಾಕಿ. ರಾಸಾಯನಿಕ ಗೊಬ್ಬರವನ್ನು ಮಣ್ಣಿನ ಪರೀಕ್ಷಾ ವರದಿಯಂತೆ (Soil Health Card) 3 ಹಂತಗಳಲ್ಲಿ (ಬಿತ್ತನೆ, ಕವಲೊಡೆಯುವಿಕೆ, ಕಾಳು ಕಟ್ಟುವ ಹಂತ) ವಿಭಜಿಸಿ ನೀಡಿ.",
        "response_en": "For balanced nutrition, apply 4 tonnes of Farm Yard Manure (FYM) per acre during primary tillage. Split Nitrogen (Urea) into 3 splits (basal, tillering, panicle emergence) to prevent nutrient leaching. Check the 'Soil & Fertilizer Guide' tab.",
        "response_hi": "संतुलित पोषण के लिए जुताई के समय प्रति एकड़ 4 टन गोबर की खाद डालें। यूरिया को 3 भागों में बांटकर दें (बुवाई, कल्ले फूटते समय और फूल आने पर)। विस्तृत जानकारी के लिए सॉइल गाइड देखें।"
    },
    {
        "intents": ["government_schemes", "subsidies", "raitha_siri"],
        "keywords_kn": ["ಯೋಜನೆ", "ಸಬ್ಸಿಡಿ", "ರೈತ ಸಿರಿ", "ಗಂಗಾ ಕಲ್ಯಾಣ", "ಕಿಸಾನ್"],
        "keywords_en": ["scheme", "subsidy", "raitha siri", "pm kisan", "ganga kalyana", "financial"],
        "keywords_hi": ["योजना", "सब्सिडी", "पीएम किसान", "गंगा कल्याण", "ऋण"],
        "response_kn": "ಕರ್ನಾಟಕದ ಪ್ರಮುಖ ರೈತ ಯೋಜನೆಗಳು: 1) ರೈತ ಸಿರಿ (ಸಿರಿಧಾನ್ಯ ಬೆಳೆಯಲು ಹೆಕ್ಟೇರ್‌ಗೆ ₹10,000 ಪ್ರೋತ್ಸಾಹಧನ), 2) ಕೃಷಿ ಭಾಗ್ಯ (ಕೃಷಿ ಹೊಂಡಕ್ಕೆ 80% ಸಬ್ಸಿಡಿ), 3) ಗಂಗಾ ಕಲ್ಯಾಣ (ಉಚಿತ ಕೊಳವೆ ಬಾವಿ). ಅರ್ಜಿ ಸಲ್ಲಿಸಲು ಸೇವಾ ಸಿಂಧು ಅಥವಾ 'Government Schemes' ಟ್ಯಾಬ್ ನೋಡಿ.",
        "response_en": "Key Karnataka schemes: 1) Raitha Siri (₹10,000/ha incentive for millets), 2) Krishi Bhagya (up to 80% subsidy on farm ponds & polyhouse), 3) Ganga Kalyana (free borewell & pump for small/marginal farmers). Details under 'Government Schemes' tab.",
        "response_hi": "कर्नाटक की प्रमुख योजनाएं: 1) रैत सिरी (मिलेट्स के लिए ₹10,000 प्रति हेक्टेयर), 2) कृषि भाग्य (कृषि तालाब पर 80% सब्सिडी), 3) गंगा कल्याण योजना। पूरी जानकारी के लिए 'सरकारी योजनाएं' टैब देखें।"
    },
    {
        "intents": ["dairy_livestock", "cow_milk", "cattle"],
        "keywords_kn": ["ಹಸು", "ಹಾಲು", "ದನ", "ಕುರಿ", "ಜಾನುವಾರು", "ಲಸಿಕೆ"],
        "keywords_en": ["cow", "milk", "cattle", "livestock", "dairy", "vaccination"],
        "keywords_hi": ["गाय", "भैंस", "दूध", "पशुपालन", "टीकाकरण"],
        "response_kn": "ಹಸುವಿನ ಹಾಲಿನ ಇಳುವರಿ ಹೆಚ್ಚಿಸಲು: ಪ್ರತಿದಿನ 20-25 ಕೆಜಿ ಹಸಿರು ಮೇವು, 5-6 ಕೆಜಿ ಒಣ ಮೇವು ಮತ್ತು ದಿನಕ್ಕೆ 2-3 ಕೆಜಿ ಸಮತೋಲಿತ ಪಶು ಆಹಾರ (KMF ನಂದಿನಿ ಫೀಡ್ಸ್) ನೀಡಿ. 50 ಗ್ರಾಂ ಖನಿಜ ಮಿಶ್ರಣವನ್ನು (Mineral Mixture) ತಪ್ಪದೇ ಕುಡಿಸಿ. ಕಾಲುಬಾಯಿ ಜ್ವರದ (FMD) ಲಸಿಕೆ 6 ತಿಂಗಳಿಗೊಮ್ಮೆ ಕೊಡಿಸಿ.",
        "response_en": "To boost dairy milk yield: Provide 20-25 kg green fodder (CO-4 / Super Napier), 5 kg dry straw, and 1 kg concentrate feed for every 2.5 litres of milk. Add 50g mineral mixture daily. Ensure bi-annual FMD & Brucellosis vaccinations.",
        "response_hi": "गाय का दूध बढ़ाने के लिए: प्रतिदिन 20-25 किलो हरा चारा, 5 किलो सूखा चारा और प्रति 2.5 लीटर दूध पर 1 किलो संतुलित दाना दें। साथ ही 50 ग्राम खनिज मिश्रण दें और खुरपका-मुंहपका (FMD) का टीका अवश्य लगवाएं।"
    }
]


def process_farmer_query(query_text, language="kn"):
    """
    Identifies intent from text or voice transcript and returns appropriate
    farming answer in preferred language (Kannada, English, or Hindi).
    """
    if not query_text or not query_text.strip():
        if language == "kn":
            return "ದಯವಿಟ್ಟು ನಿಮ್ಮ ಕೃಷಿ ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳಿ. (ಉದಾಹರಣೆಗೆ: ರಾಗಿ ಬಿತ್ತನೆ ಯಾವಾಗ?, ಇಂದಿನ ಟೊಮೇಟೊ ಬೆಲೆ ಎಷ್ಟು?)"
        elif language == "hi":
            return "कृपया अपना कृषि प्रश्न पूछें। (उदाहरण: रागी की बुवाई कब करें? आज का टमाटर भाव क्या है?)"
        else:
            return "Please ask your agricultural question. (e.g., When to sow Ragi? What is today's tomato market rate?)"

    query_lower = query_text.lower().strip()

    # Score each knowledge base entry
    best_match = None
    best_score = 0

    for item in KB:
        score = 0
        # Check Kannada keywords
        for kw in item["keywords_kn"]:
            if kw in query_text:
                score += 3
        # Check English keywords
        for kw in item["keywords_en"]:
            if re.search(r'\b' + re.escape(kw) + r'\b', query_lower):
                score += 3
        # Check Hindi keywords
        for kw in item["keywords_hi"]:
            if kw in query_text:
                score += 3

        if score > best_score:
            best_score = score
            best_match = item

    if best_match and best_score >= 3:
        if language == "kn":
            reply = best_match["response_kn"]
        elif language == "hi":
            reply = best_match["response_hi"]
        else:
            reply = best_match["response_en"]
        
        return {
            "success": True,
            "response": reply,
            "intent": best_match["intents"][0],
            "language": language
        }

    # Fallback response with helpful prompt
    if language == "kn":
        fallback = (
            f"ನಮಸ್ಕಾರ! ನಿಮ್ಮ ಪ್ರಶ್ನೆ: '{query_text}'. "
            "ನಾನು ರಾಗಿ, ಭತ್ತ, ಕಬ್ಬು, ಹಣ್ಣು-ತರಕಾರಿಗಳ ಬೇಸಾಯ, ಕೀಟ ರೋಗ ನಿಯಂತ್ರಣ, "
            "ಕರ್ನಾಟಕ APMC ಮಾರುಕಟ್ಟೆ ದರಗಳು, ಸರ್ಕಾರಿ ಯೋಜನೆಗಳು ಮತ್ತು ಜಾನುವಾರು ಪಾಲನೆ ಬಗ್ಗೆ ತಕ್ಷಣ ಮಾರ್ಗದರ್ಶನ ನೀಡಬಲ್ಲೆ. "
            "ದಯವಿಟ್ಟು ಸ್ಪಷ್ಟವಾದ ವಿಷಯದೊಂದಿಗೆ ಕೇಳಿ."
        )
    elif language == "hi":
        fallback = (
            f"नमस्ते! आपके सवाल '{query_text}' के संबंध में: "
            "मैं फसलों की बुवाई, कीट व रोग नियंत्रण, कर्नाटक एपीएमसी मंडी भाव, "
            "सरकारी योजनाओं और डेयरी प्रबंधन के बारे में पूरी जानकारी दे सकता हूँ। कृपया अपना प्रश्न दोबारा पूछें।"
        )
    else:
        fallback = (
            f"Namaskara! Regarding your query: '{query_text}'. "
            "I can assist you with crop cultivation (Ragi, Paddy, Sugarcane, Tomato), pest & disease remedies, "
            "Karnataka APMC market prices, government schemes, and dairy management. Please ask with specific topic keywords."
        )

    return {
        "success": True,
        "response": fallback,
        "intent": "general_inquiry",
        "language": language
    }
