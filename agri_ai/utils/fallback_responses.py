"""
Expert Agricultural Fallback Responses
Used when Ollama is unavailable
"""

FALLBACK_RESPONSES = {
    "Crop Disease": """## 🦠 Crop Disease Advisory

**Immediate Steps:**
1. **Identify** — Note symptoms: leaf spots, wilting, discoloration, lesions, or mold
2. **Isolate** — Remove and destroy infected plant parts immediately (do NOT compost)
3. **Treat Based on Type:**
   - 🍄 **Fungal**: Mancozeb 75WP @ 2.5 g/L **or** Copper Oxychloride 50WP @ 3 g/L
   - 🦠 **Bacterial**: Streptomycin Sulphate 90% @ 0.5 g/L + Copper Oxychloride
   - 🌿 **Viral**: Control vector insects (aphids/whiteflies); no direct cure

**Preventive Measures:**
- ✅ Use certified disease-resistant seeds
- ✅ Practice 3-year crop rotation
- ✅ Avoid overhead irrigation — use drip/furrow
- ✅ Apply Trichoderma viride @ 4 kg/ha as biological control
- ✅ Maintain proper plant spacing for air circulation

**Government Help:**
- 📞 Kisan Call Centre: **1800-180-1551** (Toll Free, 24/7)
- 🏢 Visit nearest Krishi Vigyan Kendra (KVK)
- 🌐 Check: icar.org.in for disease identification

📞 **Next Step:** Collect a diseased plant sample and visit your Block Agriculture Officer (BAO) for free disease diagnosis.""",

    "Fertilizer": """## 🧪 Fertilizer Recommendation

**4R Nutrient Stewardship Principle:**
- **Right Source** — Match fertilizer to crop need (based on Soil Health Card)
- **Right Rate** — General: 120:60:40 kg N:P:K per hectare
- **Right Time** — 50% basal at sowing + 50% top dressing at critical stages
- **Right Place** — Band placement near root zone (not broadcast)

**Crop-Specific NPK Guide:**
| Crop | N (kg/ha) | P (kg/ha) | K (kg/ha) |
|------|-----------|-----------|-----------|
| Paddy | 120 | 60 | 60 |
| Wheat | 120 | 60 | 40 |
| Cotton | 180 | 90 | 60 |
| Tomato | 200 | 150 | 100 |
| Sugarcane | 250 | 115 | 115 |

**Organic Alternatives:**
- 🌿 Vermicompost: 2-3 tonnes/hectare
- 🐄 Farm Yard Manure (FYM): 10-15 tonnes/hectare
- 🌱 Biofertilizers: Rhizobium + PSB + Azospirillum (saves 25% N cost)

**Government Scheme:** Free Soil Health Card — soilhealth.dac.gov.in

📞 **Next Step:** Get your **Soil Health Card** from the nearest soil testing lab for precise, crop-specific fertilizer recommendations.""",

    "Irrigation": """## 💧 Irrigation Advisory

**Water Requirements by Crop:**
| Crop | Total Water | Critical Stages |
|------|-------------|-----------------|
| Paddy | 1200-1400 mm | Tillering, Panicle initiation |
| Wheat | 400-450 mm | CRI, Tillering, Grain filling |
| Cotton | 600-700 mm | Flowering, Boll development |
| Sugarcane | 1500-1800 mm | Grand growth period |
| Tomato | 400-600 mm | Flowering, Fruit set |

**Water-Saving Technologies:**
1. **Drip Irrigation** — Saves 40-60% water; 55% subsidy under PMKSY
2. **Sprinkler** — Saves 25-40% water; ideal for wheat and vegetables
3. **SRI (System of Rice Intensification)** — Saves 25-50% water in paddy

**Scheduling Tips:**
- 💡 Irrigate in early morning or evening to reduce evaporation by 30%
- 📱 Use **Kisan Suvidha** app for weather-based irrigation scheduling
- 🔧 Use tensiometers to monitor soil moisture

**PMKSY Scheme:** 55% subsidy on drip/sprinkler installation for small farmers
📞 Apply at district agriculture office or online at pmksy.gov.in

📞 **Next Step:** Apply for **PMKSY subsidy** at your nearest agriculture office to install drip irrigation and save water + cost.""",

    "Market Price": """## 📈 Market Price Information

**Real-Time Price Portals:**
| Portal | URL | What You Get |
|--------|-----|-------------|
| Agmarknet | agmarknet.gov.in | Daily APMC arrival & prices |
| eNAM | enam.gov.in | Live online trading prices |
| Kisan Suvidha | App (Play Store) | Prices + weather + advisories |
| SMS Service | SMS "MANDI" to 7738299899 | Prices via SMS |

**MSP (Minimum Support Price) 2024-25:**
| Crop | MSP (₹/quintal) |
|------|----------------|
| Paddy (Common) | ₹2,300 |
| Wheat | ₹2,275 |
| Cotton (M-staple) | ₹7,121 |
| Groundnut | ₹6,783 |
| Soybean | ₹4,892 |
| Maize | ₹2,225 |

**Tips to Get Better Price:**
- 📦 Join a **Farmer Producer Organization (FPO)** for collective bargaining
- 🌐 Use **eNAM** to sell to buyers across India
- ⏰ Monitor prices for 2-3 weeks before selling
- 🏪 Compare at least 3 APMC mandis before choosing

📞 **Next Step:** Register on **eNAM** (enam.gov.in) to access 1,361 mandis nationwide and get better prices.""",

    "Weather": """## ⛅ Weather & Agricultural Advisory

**Best Weather Resources for Farmers:**
| App/Portal | Focus |
|------------|-------|
| Meghdoot App | Village-level 5-day agro-weather |
| Kisan Suvidha App | Crop-specific weather alerts |
| IMD Mausam | mausam.imd.gov.in — 5-day forecast |
| Damini App | Lightning alert + safety |

**Seasonal Advisory:**

🌧 **Pre-Monsoon Checklist:**
- Prepare drainage channels to prevent waterlogging
- Stock fungicides (humid weather increases disease risk)
- Delay sowing if heavy rain forecast in 48 hours

☀️ **Drought Management:**
- Apply mulching — reduces water loss by 30-40%
- Switch to drought-tolerant varieties (e.g., MACS 6222 wheat, Sahbhagi Dhan paddy)
- Reschedule irrigation based on soil moisture

🌪 **Post-Cyclone Actions:**
- Drain excess water within 48 hours
- Apply potassium fertilizer to restore plant health
- File insurance claim under PMFBY within 72 hours

**Government Scheme:** PM Fasal Bima Yojana (PMFBY) — Crop insurance against weather damage

📞 **Next Step:** Download the **Meghdoot App** from Play Store for daily weather-based farming advisories in your language.""",

    "Pest Control": """## 🐛 Pest Control — Integrated Pest Management (IPM)

**IPM Approach (Follow This Order):**
1. **Cultural Controls** — Crop rotation, field sanitation, remove crop residue
2. **Mechanical Controls** — Yellow sticky traps, pheromone traps, light traps
3. **Biological Controls** — Trichogramma cards, Bt spray, Neem oil
4. **Chemical Controls** — Last resort only, with safety precautions

**Common Pests & Recommended Solutions:**
| Pest | Biological | Chemical (with dosage) |
|------|------------|----------------------|
| Bollworm | Bt spray + HaNPV | Chlorpyrifos 20EC @ 2 mL/L |
| Aphids | Ladybird beetles, Neem oil 3% | Imidacloprid 17.8SL @ 0.5 mL/L |
| Whitefly | Neem oil 3% | Thiamethoxam 25WG @ 0.3 g/L |
| Thrips | Predatory mites | Spinosad 45SC @ 0.3 mL/L |
| Brown Planthopper | Drain water 3 days | Buprofezin 25SC @ 1 mL/L |

**⚠️ Safety Precautions:**
- Wear gloves, mask, and goggles while spraying
- Spray in early morning or evening (not afternoon)
- Observe pre-harvest interval (PHI) strictly
- Never mix two pesticides without expert advice

📞 **Next Step:** Contact your State Agriculture Department or KVK for **Trichogramma cards** (available free/subsidized for biological control).""",

    "Soil Health": """## 🌱 Soil Health Management

**Why Soil Testing Matters:**
- Identifies pH, NPK, micronutrient levels
- Saves 20-30% on fertilizer cost
- Can increase yield by 10-15%
- Free under Soil Health Card Scheme

**Ideal Soil pH by Crop:**
| pH Range | Suitable Crops |
|----------|---------------|
| 5.5 – 6.5 | Tea, potato, groundnut, areca nut |
| 6.0 – 7.0 | Rice, wheat, maize, vegetables |
| 6.5 – 7.5 | Cotton, sugarcane, sunflower |
| 7.0 – 8.0 | Barley, mustard, sorghum |

**Soil Health Improvement Methods:**
1. 🌿 **Green Manuring** — Dhaincha, Sesbania (incorporate before flowering)
2. 🐛 **Vermicompost** — 2-3 tonnes/ha; improves structure and water retention
3. 🦠 **Biofertilizers** — Rhizobium (legumes), PSB, Azospirillum, Mycorrhiza
4. 🌾 **Crop Residue Incorporation** — Adds organic carbon to soil
5. 🏗 **Deep Ploughing** — Once in 3 years to break hardpan

**Government Scheme:** Soil Health Card — Free soil testing every 2 years
📱 Check: soilhealth.dac.gov.in

📞 **Next Step:** Get your **free Soil Health Card** from nearest KVK or Primary Agricultural Co-operative Society (PACS).""",

    "Seed Variety": """## 🌾 Seed Variety Recommendation

**How to Select the Right Variety:**
1. Choose varieties recommended by **ICAR / State Agricultural University (SAU)**
2. Match variety to your **agro-climatic zone** and soil type
3. Prefer **certified seeds** with germination rate > 85%
4. Check disease resistance, maturity duration, and yield potential

**Popular High-Yielding Varieties:**
| Crop | Variety | Yield (t/ha) | Special Feature |
|------|---------|-------------|-----------------|
| Paddy | Swarna Sub1 | 5-6 | Flood tolerant |
| Wheat | HD 3086 | 5-6 | Heat tolerant |
| Cotton | MRC 7017 | 20-25 (quintal) | Bollworm tolerant |
| Maize | HQPM 1 | 6-8 | High protein |
| Tomato | Arka Rakshak | 80-100 | Triple disease resistant |

**Seed Treatment (Mandatory Before Sowing):**
- 🌡 **Fungicide**: Thiram 75% WS @ 2.5 g/kg seed
- 🦠 **Biofertilizer**: Trichoderma viride @ 4 g/kg seed
- 💧 **Biopriming**: Soak in water 8-12 hours before sowing

**Where to Buy Certified Seeds:**
- Government Seed Corporations (state-wise)
- IFFCO, KRIBHCO seed outlets
- Nearest Primary Agriculture Co-operative (PACS)

📞 **Next Step:** Visit the **National Seed Corporation** website (indseed.com) or your nearest KVK for recommended certified seeds.""",

    "Govt Scheme": """## 🏛️ Key Government Schemes for Farmers 2024-25

**Direct Income Support:**
| Scheme | Benefit | How to Apply |
|--------|---------|-------------|
| **PM-Kisan** | ₹6,000/year (3 installments) | pmkisan.gov.in |
| **PM-KISAN Maandhan** | Pension ₹3,000/month after age 60 | CSC centre |
| **Kisan Credit Card** | Low-interest crop loan (4-7%) | Nearest bank |

**Insurance & Risk Coverage:**
| Scheme | Benefit | How to Apply |
|--------|---------|-------------|
| **PM Fasal Bima Yojana** | Crop loss insurance | pmfby.gov.in or PMFBY app |
| **PM Crop Insurance** | Weather-based insurance | Bank or insurance company |

**Input Subsidies:**
- 🌊 **PMKSY** — 55% subsidy on drip/sprinkler installation
- 🧪 **Soil Health Card** — Free soil testing every 2 years
- 🌾 **Seed Subsidy** — 25-50% subsidy on certified seeds (state-wise)
- ⚡ **PM-KUSUM** — Solar pump subsidy (90% govt funded)

**Helplines:**
- 📞 PM-Kisan: **155261** or **011-24300606**
- 📞 Kisan Call Centre: **1800-180-1551** (24/7, free, all languages)
- 📞 Agriculture Ministry: **1800-11-8551**

**Documents Needed for Most Schemes:**
Aadhaar card ✓ | Land records (patta/khatauni) ✓ | Bank passbook ✓ | Mobile number ✓

📞 **Next Step:** Visit **pmkisan.gov.in** to check/register for PM-Kisan, or your nearest **CSC (Common Service Centre)** for all scheme applications.""",

    "General Query": """## 📋 Agricultural Advisory

Thank you for reaching out! Here are the best resources for your farming queries:

**Expert Support:**
- 📞 **Kisan Call Centre**: **1800-180-1551** — Free, 24/7, available in all Indian languages
- 🌐 **ICAR Portal**: icar.org.in — Research-backed recommendations
- 🌾 **Agrisnet**: agrisnet.gov.in — State-wise agricultural information

**Key Mobile Apps for Farmers:**
| App | Purpose |
|-----|---------|
| Kisan Suvidha | Weather, prices, advisories |
| mKisan | SMS-based government updates |
| eNAM | Market prices & online trading |
| Meghdoot | Agro-weather forecasts |
| Fasal | AI-based crop advisory |
| Krishi Jagran | Farming news & tips |

**Nearest Help:**
- 🏢 **Krishi Vigyan Kendra (KVK)** — District-level farm advisory
- 👨‍💼 **Block Agriculture Officer (BAO)** — Block-level support
- 🏬 **Primary Agriculture Co-operative (PACS)** — Seeds, credit, inputs

Please describe your specific farming problem in more detail — mention your crop, location, and symptoms for more precise advice.

📞 **Next Step:** Call **1800-180-1551** (Kisan Call Centre) to speak with an agricultural expert in your own language — absolutely free!"""
}


def get_fallback_response(category: str) -> str:
    """Get fallback response for a given category."""
    return FALLBACK_RESPONSES.get(category, FALLBACK_RESPONSES["General Query"])
