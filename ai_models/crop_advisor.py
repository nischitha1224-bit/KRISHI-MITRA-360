"""
KRISHI MITRA 360° - AI Crop Recommendation Engine
Calibrated for Karnataka Agro-Climatic Zones (UAS Bangalore/Dharwad & ICAR standards)
"""

CROP_DATABASE = [
    {
        "id": "ragi",
        "name": "Finger Millet (Ragi / ರಾಗಿ)",
        "category": "Millet / Food Grain",
        "suitable_soils": ["Red Loamy", "Sandy Loam", "Laterite", "Alluvial"],
        "min_ph": 5.0,
        "max_ph": 7.8,
        "ideal_ph": 6.5,
        "seasons": ["Kharif", "Summer"],
        "water_needs": ["Rainfed", "Low", "Moderate"],
        "min_n": 40, "max_n": 80,
        "min_p": 20, "max_p": 50,
        "min_k": 20, "max_k": 40,
        "duration_days": "105 - 120 days",
        "yield_per_acre": "14 - 18 Quintals",
        "profit_potential": "High (Staple grain, drought hardy, guaranteed MSP)",
        "advisory": "Ideal for southern Karnataka (Mandya, Hassan, Tumakuru, Kolar). Requires minimal water, highly resistant to pest attacks. Recommended varieties: GPU-28, ML-365, Indaf-8.",
        "icon": "fa-seedling",
        "market_demand": "High (MSP: ₹4,290/quintal)"
    },
    {
        "id": "paddy",
        "name": "Paddy / Rice (ಭತ್ತ)",
        "category": "Cereal",
        "suitable_soils": ["Clayey", "Black Clayey", "Alluvial", "Red Loamy"],
        "min_ph": 5.0,
        "max_ph": 7.2,
        "ideal_ph": 6.0,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["High", "Moderate"],
        "min_n": 80, "max_n": 150,
        "min_p": 40, "max_p": 70,
        "min_k": 40, "max_k": 80,
        "duration_days": "125 - 145 days",
        "yield_per_acre": "22 - 28 Quintals",
        "profit_potential": "Moderate to High (Water dependent, strong local consumption)",
        "advisory": "Requires standing water or alternate wetting & drying (AWD). Suitable for Cauvery basin, Tungabhadra command area and Coastal belt. Varieties: Jyothi, Jaya, IR-64, BPT-5204 (Sona Masoori).",
        "icon": "fa-wheat-awn",
        "market_demand": "Consistent (MSP: ₹2,300/quintal)"
    },
    {
        "id": "sugarcane",
        "name": "Sugarcane (ಕಬ್ಬು)",
        "category": "Cash Crop",
        "suitable_soils": ["Black Clayey", "Alluvial", "Red Loamy"],
        "min_ph": 6.0,
        "max_ph": 8.0,
        "ideal_ph": 7.0,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["High"],
        "min_n": 150, "max_n": 250,
        "min_p": 60, "max_p": 100,
        "min_k": 80, "max_k": 150,
        "duration_days": "330 - 365 days (1 year)",
        "yield_per_acre": "45 - 60 Tonnes",
        "profit_potential": "Very High (FRP guaranteed payment via sugar mills)",
        "advisory": "Needs perennial water source (Canal/Drip). Highly remunerative in Mandya, Belagavi, Bagalkote, Mysuru. Practice trash mulching to save 30% water.",
        "icon": "fa-tree",
        "market_demand": "Guaranteed FRP (₹3,400/tonne)"
    },
    {
        "id": "maize",
        "name": "Maize / Corn (ಮೆಕ್ಕೆಜೋಳ)",
        "category": "Coarse Cereal",
        "suitable_soils": ["Red Loamy", "Black Clayey", "Sandy Loam"],
        "min_ph": 5.8,
        "max_ph": 7.8,
        "ideal_ph": 6.8,
        "seasons": ["Kharif", "Rabi"],
        "water_needs": ["Moderate", "Low"],
        "min_n": 80, "max_n": 140,
        "min_p": 35, "max_p": 65,
        "min_k": 35, "max_k": 60,
        "duration_days": "95 - 110 days",
        "yield_per_acre": "25 - 32 Quintals",
        "profit_potential": "High (Strong poultry feed & starch industry demand)",
        "advisory": "Excellent for Davanagere, Haveri, Shivamogga, Belagavi. Watch for Fall Armyworm (FAW); use pheromone traps and botanical neem spray.",
        "icon": "fa-wheat-awn-circle-exclamation",
        "market_demand": "Strong (₹2,100 - ₹2,400/quintal)"
    },
    {
        "id": "cotton",
        "name": "Cotton (ಹತ್ತಿ)",
        "category": "Fiber / Cash Crop",
        "suitable_soils": ["Black Clayey", "Alluvial"],
        "min_ph": 6.0,
        "max_ph": 8.2,
        "ideal_ph": 7.2,
        "seasons": ["Kharif"],
        "water_needs": ["Moderate", "Rainfed"],
        "min_n": 70, "max_n": 120,
        "min_p": 30, "max_p": 60,
        "min_k": 30, "max_k": 60,
        "duration_days": "150 - 180 days",
        "yield_per_acre": "8 - 12 Quintals",
        "profit_potential": "High (Subject to market price fluctuation)",
        "advisory": "Deep black soils of Raichur, Dharwad, Ballari, Koppal are ideal. Ensure good drainage; avoid waterlogging.",
        "icon": "fa-cloud",
        "market_demand": "High (₹6,800 - ₹7,500/quintal)"
    },
    {
        "id": "tur",
        "name": "Red Gram / Tur (ತೊಗರಿ)",
        "category": "Pulse / Legume",
        "suitable_soils": ["Black Clayey", "Red Loamy"],
        "min_ph": 6.0,
        "max_ph": 8.0,
        "ideal_ph": 7.0,
        "seasons": ["Kharif"],
        "water_needs": ["Low", "Rainfed"],
        "min_n": 20, "max_n": 40,
        "min_p": 40, "max_p": 60,
        "min_k": 20, "max_k": 40,
        "duration_days": "140 - 160 days",
        "yield_per_acre": "6 - 9 Quintals",
        "profit_potential": "Very High (Fixes atmospheric nitrogen, restores soil fertility)",
        "advisory": "Pillar crop of Kalaburagi ('Pulse Bowl of Karnataka'), Yadgir, Bidar. Varieties: TS-3R, GRG-811. Can be intercropped with Bajra or Maize.",
        "icon": "fa-bowl-rice",
        "market_demand": "Very High (MSP ₹7,550/quintal)"
    },
    {
        "id": "groundnut",
        "name": "Groundnut / Peanut (ಕಡಲೆಕಾಯಿ)",
        "category": "Oilseed / Legume",
        "suitable_soils": ["Sandy Loam", "Red Loamy"],
        "min_ph": 5.5,
        "max_ph": 7.5,
        "ideal_ph": 6.5,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["Low", "Moderate"],
        "min_n": 20, "max_n": 40,
        "min_p": 35, "max_p": 60,
        "min_k": 30, "max_k": 50,
        "duration_days": "100 - 115 days",
        "yield_per_acre": "10 - 14 Quintals",
        "profit_potential": "High (Double income from nuts and nutritious fodder haulms)",
        "advisory": "Light porous soils allow easy pegging. Apply gypsum (200 kg/acre) at flowering stage for bold pod development. Ideal for Tumakuru, Chitradurga, Chikkaballapur.",
        "icon": "fa-circle-dot",
        "market_demand": "High (MSP ₹6,783/quintal)"
    },
    {
        "id": "tomato",
        "name": "Tomato (ಟೊಮೇಟೊ)",
        "category": "Horticultural / Vegetable",
        "suitable_soils": ["Red Loamy", "Sandy Loam", "Alluvial"],
        "min_ph": 6.0,
        "max_ph": 7.5,
        "ideal_ph": 6.5,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["Moderate", "High"],
        "min_n": 80, "max_n": 130,
        "min_p": 50, "max_p": 80,
        "min_k": 60, "max_k": 100,
        "duration_days": "90 - 120 days",
        "yield_per_acre": "180 - 250 Quintals (Hybrid)",
        "profit_potential": "Very High (High return, fast cycle, Kolar APMC hub)",
        "advisory": "Drip irrigation with fertigation gives 30% higher yields. Use staking for indeterminant varieties. Watch for early blight in humid weather.",
        "icon": "fa-apple-whole",
        "market_demand": "Volatile but lucrative (₹1,500 - ₹3,500/quintal)"
    },
    {
        "id": "onion",
        "name": "Onion (ಈರುಳ್ಳಿ)",
        "category": "Horticultural / Bulb",
        "suitable_soils": ["Red Loamy", "Sandy Loam", "Black Clayey"],
        "min_ph": 6.0,
        "max_ph": 7.5,
        "ideal_ph": 6.8,
        "seasons": ["Kharif", "Rabi"],
        "water_needs": ["Moderate"],
        "min_n": 60, "max_n": 100,
        "min_p": 35, "max_p": 60,
        "min_k": 50, "max_k": 90,
        "duration_days": "110 - 130 days",
        "yield_per_acre": "100 - 140 Quintals",
        "profit_potential": "High (Hubballi, Bagalkote, Chitradurga are key markets)",
        "advisory": "Avoid heavy waterlogged clay soils. Raised bed planting with micro-sprinklers prevents bulb rot. Varieties: Arka Kalyan, Bhima Super.",
        "icon": "fa-egg",
        "market_demand": "Consistent (₹1,800 - ₹3,200/quintal)"
    },
    {
        "id": "arecanut",
        "name": "Arecanut / Betelnut (ಅಡಿಕೆ)",
        "category": "Plantation Crop",
        "suitable_soils": ["Laterite", "Red Loamy", "Alluvial"],
        "min_ph": 5.0,
        "max_ph": 7.0,
        "ideal_ph": 6.0,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["High", "Moderate"],
        "min_n": 80, "max_n": 120,
        "min_p": 30, "max_p": 50,
        "min_k": 100, "max_k": 180,
        "duration_days": "Perennial (Bearing starts from year 5)",
        "yield_per_acre": "12 - 16 Quintals (Dry Chali/Rashi)",
        "profit_potential": "Exceptionally High (Long-term commercial asset)",
        "advisory": "Thrives in Malnad & Coastal belts (Shivamogga, Chikkamagaluru, Dakshina Kannada, Uttara Kannada). Provide adequate summer irrigation and intercrop with pepper or banana.",
        "icon": "fa-cannabis",
        "market_demand": "Premium (₹42,000 - ₹54,000/quintal)"
    },
    {
        "id": "coffee",
        "name": "Coffee (Robusta / Arabica - ಕಾಫಿ)",
        "category": "Plantation Crop",
        "suitable_soils": ["Laterite", "Red Loamy"],
        "min_ph": 5.0,
        "max_ph": 6.5,
        "ideal_ph": 5.8,
        "seasons": ["Kharif", "Rabi", "Summer"],
        "water_needs": ["Moderate", "High"],
        "min_n": 70, "max_n": 110,
        "min_p": 30, "max_p": 50,
        "min_k": 70, "max_k": 120,
        "duration_days": "Perennial (Harvest Nov-Feb)",
        "yield_per_acre": "8 - 12 Bags (Clean coffee)",
        "profit_potential": "High (Strong domestic & export market)",
        "advisory": "Requires two-tier shade trees (Silver Oak, Dadap). Hill tracts of Kodagu, Hassan (Sakleshpur) and Chikkamagaluru. Blossom showers in March are critical.",
        "icon": "fa-mug-hot",
        "market_demand": "High Export Value (₹7,500 - ₹9,200/50kg bag)"
    },
    {
        "id": "sunflower",
        "name": "Sunflower (ಸೂರ್ಯಕಾಂತಿ)",
        "category": "Oilseed",
        "suitable_soils": ["Black Clayey", "Red Loamy"],
        "min_ph": 6.5,
        "max_ph": 8.0,
        "ideal_ph": 7.2,
        "seasons": ["Kharif", "Rabi"],
        "water_needs": ["Low", "Moderate"],
        "min_n": 40, "max_n": 70,
        "min_p": 35, "max_p": 60,
        "min_k": 25, "max_k": 45,
        "duration_days": "85 - 95 days",
        "yield_per_acre": "7 - 10 Quintals",
        "profit_potential": "Moderate to High (Short duration, drought resilient)",
        "advisory": "Grows vigorously in North Karnataka (Bagalkote, Koppal, Vijayapura). High seed oil content (40-42%). Good crop rotation breaker.",
        "icon": "fa-sun",
        "market_demand": "High (MSP ₹7,280/quintal)"
    }
]


def recommend_crops(location, soil_type, soil_ph, n_val=None, p_val=None, k_val=None, land_size=1.0, season="Kharif", water_source="Moderate"):
    """
    Evaluates all crops against farmer inputs and outputs ranked recommendations
    with match score percentage, reasoning, and practical cultivation guide.
    """
    try:
        soil_ph = float(soil_ph)
    except (ValueError, TypeError):
        soil_ph = 6.5

    try:
        land_size = float(land_size)
    except (ValueError, TypeError):
        land_size = 1.0

    scored_crops = []

    for crop in CROP_DATABASE:
        score = 0
        reasons = []

        # 1. Soil Type Match (Weight: 30%)
        matched_soil = False
        for s in crop["suitable_soils"]:
            if s.lower() in soil_type.lower() or soil_type.lower() in s.lower():
                matched_soil = True
                break
        
        if matched_soil:
            score += 30
            reasons.append(f"Highly compatible with {soil_type} soil structure.")
        else:
            score += 10
            reasons.append(f"Sub-optimal soil texture; requires organic matter / FYM conditioning.")

        # 2. Soil pH Match (Weight: 25%)
        if crop["min_ph"] <= soil_ph <= crop["max_ph"]:
            # Close to ideal pH?
            ph_diff = abs(soil_ph - crop["ideal_ph"])
            if ph_diff <= 0.4:
                score += 25
                reasons.append(f"Soil pH {soil_ph} is right in the sweet spot (ideal: {crop['ideal_ph']}).")
            else:
                score += 20
                reasons.append(f"Soil pH {soil_ph} is within permissible range ({crop['min_ph']} - {crop['max_ph']}).")
        elif soil_ph < crop["min_ph"]:
            score += 5
            reasons.append(f"Soil is slightly acidic for this crop; apply agricultural lime / dolomite.")
        else:
            score += 5
            reasons.append(f"Soil is somewhat alkaline; apply gypsum or sulfur compost.")

        # 3. Season Compatibility (Weight: 20%)
        if season in crop["seasons"]:
            score += 20
            reasons.append(f"Perfect agronomic timing for {season} season planting.")
        else:
            score += 5
            reasons.append(f"Off-season for traditional planting; requires protected/controlled micro-climate.")

        # 4. Water Availability (Weight: 15%)
        # Normalizing water levels
        water_levels = {
            "Rainfed": 1,
            "Low": 2,
            "Moderate": 3,
            "High": 4
        }
        farmer_w = water_levels.get(water_source, 2)
        crop_w_scores = [water_levels.get(w, 2) for w in crop["water_needs"]]

        if farmer_w in crop_w_scores:
            score += 15
            reasons.append(f"Water availability matches crop hydrology ({water_source}).")
        elif farmer_w > max(crop_w_scores):
            score += 13
            reasons.append("Sufficient water available; drip irrigation advised to avoid root rot.")
        else:
            score += 4
            reasons.append("Water stress likely; requires mulch or supplemental irrigation.")

        # 5. NPK / Nutrient Match (Weight: 10%)
        if n_val is not None and p_val is not None and k_val is not None:
            try:
                n, p, k = float(n_val), float(p_val), float(k_val)
                n_match = crop["min_n"] <= n <= crop["max_n"] * 1.5
                p_match = crop["min_p"] <= p <= crop["max_p"] * 1.5
                k_match = crop["min_k"] <= k <= crop["max_k"] * 1.5
                matches = sum([n_match, p_match, k_match])
                score += int((matches / 3.0) * 10)
                reasons.append(f"Soil fertility levels (N:{n}, P:{p}, K:{k}) evaluated.")
            except (ValueError, TypeError):
                score += 8
        else:
            score += 8  # Default standard benchmark

        match_percentage = min(score, 98)

        # Estimate Total Production for the Farmer's Acreage
        yield_str = crop["yield_per_acre"]
        est_production = f"For {land_size} acre(s): Approx {yield_str.split(' ')[0]} to {yield_str.split(' ')[2]} {yield_str.split(' ')[3]}" if len(yield_str.split(' ')) >= 4 else yield_str

        scored_crops.append({
            "id": crop["id"],
            "name": crop["name"],
            "category": crop["category"],
            "match_percentage": match_percentage,
            "duration": crop["duration_days"],
            "yield_per_acre": crop["yield_per_acre"],
            "estimated_total_yield": est_production,
            "profit_potential": crop["profit_potential"],
            "market_demand": crop["market_demand"],
            "advisory": crop["advisory"],
            "reasons": reasons,
            "icon": crop["icon"]
        })

    # Sort descending by match score
    scored_crops.sort(key=lambda x: x["match_percentage"], reverse=True)
    return scored_crops
