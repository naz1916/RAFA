# Copied from the hybrid-expansion notebook.
QE_MODE = "hybrid"
CANDIDATES_K = 20

# Topic dictionary used for query expansion
TOPIC_EXPANSION_DICTIONARY = {

    # =====================================================
    # 1. RESUSCITATION
    # =====================================================

    "unresponsive_breathing_normally": {
        "topic": "Unresponsive and breathing normally",
        "aliases": [
            "unconscious but breathing",
            "not waking up but breathing",
            "passed out and still breathing",
            "unresponsive person breathing",
            "person cannot be awakened"
        ],
        "symptoms": [
            "loss of consciousness",
            "does not respond",
            "normal breathing",
            "unresponsive"
        ],
        "search_terms": [
            "recovery position",
            "monitor breathing",
            "level of responsiveness",
            "airway management"
        ]
    },

    "adult_abnormal_breathing": {
        "topic": "Unresponsive and abnormal breathing (adolescent and adult)",
        "aliases": [
            "adult not breathing",
            "unconscious and gasping",
            "not breathing normally",
            "person collapsed and not responding",
            "adult cardiac arrest"
        ],
        "symptoms": [
            "agonal breathing",
            "gasping",
            "absent breathing",
            "abnormal breathing",
            "unresponsive"
        ],
        "search_terms": [
            "cardiac arrest",
            "adult CPR",
            "chest compressions",
            "rescue breaths",
            "resuscitation"
        ]
    },

    "child_baby_abnormal_breathing": {
        "topic": "Unresponsive and abnormal breathing (baby and child)",
        "aliases": [
            "baby not breathing",
            "infant unconscious",
            "child not breathing normally",
            "child collapsed",
            "baby gasping",
            "paediatric cardiac arrest"
        ],
        "symptoms": [
            "unresponsive infant",
            "abnormal breathing",
            "absent breathing",
            "gasping",
            "loss of responsiveness"
        ],
        "search_terms": [
            "infant CPR",
            "child CPR",
            "paediatric resuscitation",
            "chest compressions",
            "rescue breaths"
        ]
    },

    "defibrillator_resuscitation": {
        "topic": "Unresponsive and abnormal breathing when a defibrillator is available",
        "aliases": [
            "using an AED",
            "automatic defibrillator",
            "electric shock for cardiac arrest",
            "defibrillation",
            "person needs an AED"
        ],
        "symptoms": [
            "unresponsive",
            "abnormal breathing",
            "suspected cardiac arrest"
        ],
        "search_terms": [
            "automated external defibrillator",
            "AED",
            "defibrillation",
            "CPR with AED",
            "cardiac arrest"
        ]
    },

    "opioid_overdose": {
        "topic": "Unresponsive and abnormal breathing with suspected opioid overdose",
        "aliases": [
            "suspected opioid poisoning",
            "drug overdose and unconsciousness",
            "overdose with slow breathing",
            "person overdosed and is unresponsive"
        ],
        "symptoms": [
            "unresponsiveness",
            "slow or absent breathing",
            "abnormal breathing",
            "suspected overdose"
        ],
        "search_terms": [
            "opioid overdose",
            "naloxone",
            "resuscitation",
            "respiratory depression",
            "emergency medical services"
        ]
    },

    "drowning": {
        "topic": "Drowning",
        "aliases": [
            "person submerged in water",
            "near drowning",
            "almost drowned",
            "water inhalation",
            "person rescued from water"
        ],
        "symptoms": [
            "breathing difficulties",
            "unresponsiveness",
            "abnormal breathing",
            "respiratory distress"
        ],
        "search_terms": [
            "drowning resuscitation",
            "water-related emergency",
            "CPR after drowning",
            "breathing assessment"
        ]
    },

    # =====================================================
    # 2. BREATHING PROBLEMS
    # =====================================================

    "breathing_difficulties": {
        "topic": "Breathing difficulties",
        "aliases": [
            "shortness of breath",
            "cannot catch my breath",
            "difficulty breathing",
            "trouble breathing",
            "breathlessness",
            "cannot breathe properly"
        ],
        "symptoms": [
            "rapid breathing",
            "wheezing",
            "gasping",
            "chest tightness",
            "laboured breathing",
            "difficulty speaking due to breathlessness"
        ],
        "search_terms": [
            "respiratory distress",
            "breathing assessment",
            "airway obstruction",
            "respiratory difficulty",
            "emergency medical assistance"
        ]
    },

    "choking": {
        "topic": "Choking",
        "aliases": [
            "food stuck in throat",
            "something stuck in airway",
            "cannot speak while eating",
            "choking on food",
            "swallowed something wrong",
            "blocked airway",
            "cannot cough properly"
        ],
        "symptoms": [
            "ineffective cough",
            "unable to speak",
            "unable to breathe",
            "unable to cry",
            "airway obstruction",
            "difficulty breathing"
        ],
        "search_terms": [
            "foreign body airway obstruction",
            "FBAO",
            "partial airway obstruction",
            "complete airway obstruction",
            "effective cough",
            "ineffective cough",
            "back blows",
            "abdominal thrusts",
            "chest thrusts"
        ]
    },

    "asthma_attack": {
        "topic": "Asthma attack",
        "aliases": [
            "asthma flare-up",
            "cannot breathe because of asthma",
            "asthma symptoms getting worse",
            "wheezing attack",
            "asthmatic episode",
            "inhaler not working"
        ],
        "symptoms": [
            "wheezing",
            "shortness of breath",
            "chest tightness",
            "persistent coughing",
            "difficulty speaking",
            "rapid breathing"
        ],
        "search_terms": [
            "asthma exacerbation",
            "bronchoconstriction",
            "reliever inhaler",
            "asthma medication",
            "severe asthma attack",
            "emergency asthma management"
        ]
    },

    "croup": {
        "topic": "Croup",
        "aliases": [
            "barking cough",
            "seal-like cough",
            "child has barking cough",
            "noisy breathing in child",
            "child has hoarse voice"
        ],
        "symptoms": [
            "barking cough",
            "hoarse voice",
            "stridor",
            "noisy breathing",
            "breathing difficulties"
        ],
        "search_terms": [
            "upper airway infection",
            "upper airway swelling",
            "paediatric respiratory illness",
            "inspiratory stridor"
        ]
    },

    # =====================================================
    # 3. TRAUMA
    # =====================================================

    "severe_bleeding": {
        "topic": "Severe bleeding",
        "aliases": [
            "heavy bleeding",
            "blood will not stop",
            "bleeding heavily",
            "blood spurting out",
            "deep wound bleeding",
            "losing a lot of blood",
            "uncontrolled bleeding"
        ],
        "symptoms": [
            "continuous bleeding",
            "significant blood loss",
            "rapid blood loss",
            "blood pooling",
            "severe external bleeding"
        ],
        "search_terms": [
            "life-threatening external bleeding",
            "haemorrhage",
            "direct manual pressure",
            "bleeding control",
            "wound dressing",
            "tourniquet"
        ],
        "avoidance": [
            "pressure points",
            "indirect manual pressure",
            "ice to stop bleeding"
        ]
    },

    "chest_abdomen_injuries": {
        "topic": "Chest and abdomen injuries",
        "aliases": [
            "injury to chest",
            "stomach injury after accident",
            "blow to abdomen",
            "puncture wound in chest",
            "chest trauma",
            "abdominal trauma"
        ],
        "symptoms": [
            "chest pain after injury",
            "abdominal pain after trauma",
            "difficulty breathing",
            "penetrating wound",
            "internal injury signs"
        ],
        "search_terms": [
            "blunt chest trauma",
            "penetrating chest injury",
            "abdominal injury",
            "internal bleeding",
            "chest trauma management"
        ]
    },

    "amputation": {
        "topic": "Amputation",
        "aliases": [
            "body part cut off",
            "finger severed",
            "lost a finger in accident",
            "limb completely detached",
            "severed body part"
        ],
        "symptoms": [
            "complete traumatic amputation",
            "partial amputation",
            "severe bleeding",
            "detached body part"
        ],
        "search_terms": [
            "traumatic amputation",
            "preservation of amputated part",
            "stump injury",
            "bleeding control"
        ]
    },

    "cuts_grazes": {
        "topic": "Cuts and grazes",
        "aliases": [
            "small cut",
            "scraped skin",
            "scratched skin",
            "skin rubbed off",
            "minor wound",
            "skin abrasion",
            "superficial injury"
        ],
        "symptoms": [
            "broken skin",
            "minor bleeding",
            "abrasion",
            "superficial wound",
            "skin damage"
        ],
        "search_terms": [
            "wound cleaning",
            "wound irrigation",
            "wound dressing",
            "infection prevention",
            "contaminated wound"
        ]
    },

    "dental_avulsion": {
        "topic": "Dental avulsion",
        "aliases": [
            "tooth knocked out",
            "lost tooth after accident",
            "tooth fell out due to injury",
            "permanent tooth completely displaced"
        ],
        "symptoms": [
            "missing tooth after trauma",
            "dental injury",
            "bleeding gums",
            "tooth displacement"
        ],
        "search_terms": [
            "avulsed tooth",
            "traumatic tooth loss",
            "permanent tooth avulsion",
            "dental emergency",
            "tooth preservation"
        ]
    },

    "friction_blisters": {
        "topic": "Friction blisters",
        "aliases": [
            "shoe rubbing skin",
            "water blister from walking",
            "blister caused by friction",
            "skin bubble after rubbing",
            "blister on foot"
        ],
        "symptoms": [
            "fluid-filled blister",
            "skin irritation",
            "friction injury",
            "painful blister"
        ],
        "search_terms": [
            "friction injury",
            "blister protection",
            "skin damage",
            "blister care"
        ]
    },

    "burns": {
        "topic": "Burns",
        "aliases": [
            "skin burned",
            "burned by hot water",
            "boiling water spilled on skin",
            "burned by fire",
            "touched hot object",
            "chemical burn",
            "electrical burn",
            "sunburn"
        ],
        "symptoms": [
            "red skin",
            "blistering",
            "skin damage",
            "severe burn",
            "burn pain",
            "tissue injury"
        ],
        "search_terms": [
            "thermal burn",
            "scald",
            "flame burn",
            "contact burn",
            "chemical burn",
            "electrical burn",
            "burn cooling",
            "burn wound care"
        ]
    },

    "flash_eye": {
        "topic": "Flash eye",
        "aliases": [
            "eye exposed to welding light",
            "painful eye after bright light",
            "arc eye",
            "welder's flash",
            "UV eye injury"
        ],
        "symptoms": [
            "eye pain",
            "light sensitivity",
            "watery eyes",
            "foreign body sensation",
            "eye irritation"
        ],
        "search_terms": [
            "ultraviolet eye injury",
            "photokeratitis",
            "flash burn to eye",
            "eye exposure to UV radiation"
        ]
    },

    "fractures_sprains_strains": {
        "topic": "Fractures, sprains and strains",
        "aliases": [
            "broken bone",
            "twisted ankle",
            "pulled muscle",
            "joint injury",
            "sprained wrist",
            "muscle strain",
            "bone injury",
            "possible dislocation"
        ],
        "symptoms": [
            "swelling",
            "bruising",
            "pain with movement",
            "deformity",
            "reduced movement",
            "tenderness"
        ],
        "search_terms": [
            "fracture",
            "closed fracture",
            "open fracture",
            "sprain",
            "strain",
            "musculoskeletal injury",
            "joint injury",
            "limb immobilisation"
        ]
    },

    "spinal_injury": {
        "topic": "Spinal injury",
        "aliases": [
            "neck injury",
            "back injury after accident",
            "possible spine damage",
            "fell and hurt neck",
            "suspected spinal injury",
            "injured spine"
        ],
        "symptoms": [
            "neck pain",
            "back pain after trauma",
            "tingling",
            "numbness",
            "weakness in limbs",
            "loss of movement"
        ],
        "search_terms": [
            "spinal trauma",
            "spinal cord injury",
            "spinal alignment",
            "movement restriction",
            "suspected spinal fracture"
        ]
    },

    "head_injury_concussion": {
        "topic": "Head injury and concussion",
        "aliases": [
            "hit head",
            "bumped head",
            "head trauma",
            "concussion",
            "head injury after falling",
            "knocked unconscious",
            "dizzy after hitting head"
        ],
        "symptoms": [
            "headache",
            "dizziness",
            "confusion",
            "memory loss",
            "nausea",
            "vomiting",
            "loss of consciousness"
        ],
        "search_terms": [
            "traumatic brain injury",
            "mild traumatic brain injury",
            "concussion symptoms",
            "head trauma",
            "neurological deterioration"
        ]
    },

    "acute_lower_back_pain": {
        "topic": "Acute lower back pain",
        "aliases": [
            "sudden lower back pain",
            "back suddenly hurts",
            "strained lower back",
            "acute lumbar pain",
            "lower back discomfort"
        ],
        "symptoms": [
            "lower back pain",
            "lumbar discomfort",
            "restricted movement",
            "muscle spasm"
        ],
        "search_terms": [
            "acute lumbar pain",
            "mechanical back pain",
            "lower back strain",
            "back pain management"
        ]
    },

    "mammal_bites": {
        "topic": "Mammal bites",
        "aliases": [
            "dog bite",
            "cat bite",
            "human bite",
            "animal bite",
            "bitten by a mammal",
            "animal punctured skin"
        ],
        "symptoms": [
            "puncture wound",
            "torn skin",
            "bleeding",
            "swelling",
            "wound contamination"
        ],
        "search_terms": [
            "animal bite injury",
            "mammalian bite",
            "bite wound cleaning",
            "infection risk",
            "rabies exposure"
        ]
    },

    "insect_bites_stings": {
        "topic": "Insect bites or stings",
        "aliases": [
            "bee sting",
            "wasp sting",
            "mosquito bite",
            "ant bite",
            "insect sting",
            "bug bite",
            "swelling after insect bite"
        ],
        "symptoms": [
            "itching",
            "redness",
            "swelling",
            "local pain",
            "allergic reaction"
        ],
        "search_terms": [
            "insect envenomation",
            "local reaction",
            "insect sting management",
            "systemic allergic reaction",
            "anaphylaxis"
        ]
    },

    "aquatic_animal_injuries": {
        "topic": "Aquatic animal injuries",
        "aliases": [
            "jellyfish sting",
            "sea urchin injury",
            "stingray injury",
            "marine animal sting",
            "injury from sea creature",
            "stepped on sea urchin"
        ],
        "symptoms": [
            "pain after marine sting",
            "puncture wound",
            "swelling",
            "skin irritation",
            "envenomation"
        ],
        "search_terms": [
            "marine envenomation",
            "aquatic animal sting",
            "marine animal injury",
            "venomous marine organism"
        ]
    },

    "snakebites": {
        "topic": "Snakebites",
        "aliases": [
            "snake bit someone",
            "bitten by snake",
            "snake venom",
            "venomous snake bite",
            "possible snake poisoning"
        ],
        "symptoms": [
            "fang marks",
            "swelling",
            "pain",
            "bleeding",
            "systemic symptoms",
            "suspected envenomation"
        ],
        "search_terms": [
            "snake envenomation",
            "venomous bite",
            "snakebite first aid",
            "venom effects",
            "snakebite emergency"
        ]
    },

    "poisoning": {
        "topic": "Poisoning",
        "aliases": [
            "swallowed poison",
            "drank cleaning chemical",
            "accidental poisoning",
            "toxic substance exposure",
            "chemical ingestion",
            "overdose of substance",
            "poison in the body"
        ],
        "symptoms": [
            "nausea",
            "vomiting",
            "confusion",
            "abdominal pain",
            "breathing difficulties",
            "altered consciousness"
        ],
        "search_terms": [
            "toxic exposure",
            "poison ingestion",
            "chemical poisoning",
            "toxic substance",
            "poisoning first aid"
        ]
    },

    "nosebleeds": {
        "topic": "Nosebleeds",
        "aliases": [
            "nose is bleeding",
            "blood coming from nose",
            "nose won't stop bleeding",
            "nasal bleeding",
            "bleeding nostril"
        ],
        "symptoms": [
            "blood from nostrils",
            "nasal haemorrhage",
            "persistent nose bleeding"
        ],
        "search_terms": [
            "epistaxis",
            "anterior nosebleed",
            "nasal bleeding management",
            "direct pressure for nosebleed"
        ]
    },

    # =====================================================
    # 4. MEDICAL CONDITIONS
    # =====================================================

    "cardiac_chest_pain": {
        "topic": "Chest pain (cardiac)",
        "aliases": [
            "chest pain",
            "chest tightness",
            "crushing chest sensation",
            "pressure in chest",
            "heart-related chest pain",
            "pain spreading to arm",
            "possible heart attack"
        ],
        "symptoms": [
            "chest discomfort",
            "chest pressure",
            "radiating pain",
            "shortness of breath",
            "sweating",
            "nausea"
        ],
        "search_terms": [
            "cardiac chest pain",
            "acute coronary syndrome",
            "myocardial infarction",
            "heart attack",
            "cardiac emergency"
        ]
    },

    "stroke": {
        "topic": "Stroke",
        "aliases": [
            "face drooping",
            "slurred speech",
            "one-sided weakness",
            "sudden paralysis",
            "cannot speak properly",
            "sudden loss of balance",
            "possible brain attack"
        ],
        "symptoms": [
            "facial asymmetry",
            "arm weakness",
            "speech disturbance",
            "sudden confusion",
            "vision changes",
            "sudden severe headache"
        ],
        "search_terms": [
            "cerebrovascular accident",
            "CVA",
            "ischemic stroke",
            "haemorrhagic stroke",
            "FAST assessment",
            "stroke recognition"
        ]
    },

    "allergic_reaction_anaphylaxis": {
        "topic": "Allergic reaction and anaphylaxis",
        "aliases": [
            "severe allergic reaction",
            "allergy getting worse",
            "allergic shock",
            "swelling after eating",
            "reaction after insect sting",
            "throat swelling due to allergy"
        ],
        "symptoms": [
            "hives",
            "itching",
            "facial swelling",
            "tongue swelling",
            "difficulty breathing",
            "wheezing",
            "circulatory problems"
        ],
        "search_terms": [
            "anaphylaxis",
            "systemic allergic reaction",
            "severe hypersensitivity",
            "airway swelling",
            "adrenaline auto-injector",
            "epinephrine"
        ]
    },

    "shock": {
        "topic": "Shock",
        "aliases": [
            "person going into shock",
            "circulatory shock",
            "severe weakness after injury",
            "cold and clammy skin",
            "feeling faint after blood loss"
        ],
        "symptoms": [
            "pale skin",
            "cold clammy skin",
            "rapid breathing",
            "weakness",
            "confusion",
            "rapid pulse"
        ],
        "search_terms": [
            "circulatory failure",
            "poor tissue perfusion",
            "hypovolaemic shock",
            "medical shock",
            "signs of shock"
        ]
    },

    "hypoglycemia": {
        "topic": "Diabetic emergency (hypoglycemia)",
        "aliases": [
            "low blood sugar",
            "blood glucose too low",
            "diabetic person feeling weak",
            "diabetic emergency",
            "sugar level dropped",
            "shaky diabetic person"
        ],
        "symptoms": [
            "sweating",
            "shaking",
            "hunger",
            "confusion",
            "dizziness",
            "weakness",
            "altered consciousness"
        ],
        "search_terms": [
            "hypoglycaemia",
            "hypoglycemia",
            "low blood glucose",
            "diabetic emergency",
            "glucose administration",
            "blood sugar management"
        ]
    },

    "seizure": {
        "topic": "Seizure",
        "aliases": [
            "convulsion",
            "body shaking uncontrollably",
            "person suddenly jerking",
            "epileptic attack",
            "uncontrolled movements",
            "fits"
        ],
        "symptoms": [
            "uncontrolled shaking",
            "muscle stiffening",
            "jerking movements",
            "loss of consciousness",
            "temporary confusion",
            "altered awareness"
        ],
        "search_terms": [
            "epileptic seizure",
            "convulsive seizure",
            "tonic-clonic seizure",
            "postictal state",
            "seizure first aid"
        ]
    },

    "feeling_faint": {
        "topic": "Feeling faint",
        "aliases": [
            "about to pass out",
            "feeling dizzy",
            "lightheaded",
            "nearly fainted",
            "feels like collapsing",
            "temporary loss of consciousness"
        ],
        "symptoms": [
            "dizziness",
            "lightheadedness",
            "weakness",
            "sweating",
            "visual disturbance",
            "near-syncope"
        ],
        "search_terms": [
            "presyncope",
            "syncope",
            "fainting",
            "vasovagal episode",
            "loss of consciousness"
        ]
    },

    "fever": {
        "topic": "Fever",
        "aliases": [
            "high temperature",
            "body feels hot",
            "running a fever",
            "temperature is elevated",
            "child has a fever"
        ],
        "symptoms": [
            "elevated body temperature",
            "chills",
            "sweating",
            "weakness",
            "feeling hot",
            "shivering"
        ],
        "search_terms": [
            "febrile illness",
            "pyrexia",
            "high body temperature",
            "fever management",
            "fever warning signs"
        ]
    },

    "abdominal_pain": {
        "topic": "Abdominal pain",
        "aliases": [
            "stomach pain",
            "stomach ache",
            "belly pain",
            "pain in abdomen",
            "sudden stomach cramps",
            "severe abdominal discomfort"
        ],
        "symptoms": [
            "abdominal cramps",
            "nausea",
            "vomiting",
            "abdominal tenderness",
            "bloating",
            "severe abdominal pain"
        ],
        "search_terms": [
            "acute abdominal pain",
            "abdominal discomfort",
            "abdominal emergency",
            "acute abdomen"
        ]
    },

    "emergency_childbirth": {
        "topic": "Emergency childbirth",
        "aliases": [
            "baby is coming",
            "woman giving birth unexpectedly",
            "sudden labour",
            "delivery before reaching hospital",
            "unexpected childbirth",
            "imminent delivery"
        ],
        "symptoms": [
            "labour contractions",
            "urge to push",
            "baby crowning",
            "imminent birth",
            "delivery"
        ],
        "search_terms": [
            "emergency delivery",
            "unplanned childbirth",
            "birth assistance",
            "newborn care",
            "labour and delivery"
        ]
    },

    "sore_throat": {
        "topic": "Sore throat",
        "aliases": [
            "throat pain",
            "pain when swallowing",
            "scratchy throat",
            "dry throat",
            "difficulty swallowing",
            "throat irritation"
        ],
        "symptoms": [
            "painful swallowing",
            "red throat",
            "swollen tonsils",
            "swollen neck glands",
            "difficulty eating",
            "difficulty drinking"
        ],
        "search_terms": [
            "pharyngitis",
            "throat inflammation",
            "tonsillitis",
            "throat infection",
            "airway swelling"
        ]
    },

    "earache": {
        "topic": "Earache",
        "aliases": [
            "ear pain",
            "ear hurts",
            "pain inside ear",
            "sore ear",
            "ear discomfort"
        ],
        "symptoms": [
            "earache",
            "ear tenderness",
            "ear discomfort",
            "pain radiating from ear"
        ],
        "search_terms": [
            "otalgia",
            "ear pain",
            "ear infection symptoms",
            "ear discomfort"
        ]
    },

    "headache": {
        "topic": "Headache",
        "aliases": [
            "head hurts",
            "pain in head",
            "severe headache",
            "throbbing head pain",
            "pressure in head"
        ],
        "symptoms": [
            "head pain",
            "throbbing pain",
            "pressure sensation",
            "light sensitivity",
            "nausea"
        ],
        "search_terms": [
            "cephalalgia",
            "head pain",
            "acute headache",
            "headache warning signs"
        ]
    },

    "hiccups": {
        "topic": "Hiccups",
        "aliases": [
            "cannot stop hiccupping",
            "persistent hiccups",
            "repeated hiccups",
            "hiccuping continuously"
        ],
        "symptoms": [
            "involuntary diaphragm contractions",
            "repeated hiccup sounds",
            "persistent hiccup episodes"
        ],
        "search_terms": [
            "singultus",
            "diaphragmatic spasms",
            "persistent hiccups",
            "hiccup management"
        ]
    },

    # =====================================================
    # 5. ENVIRONMENTAL EMERGENCIES
    # =====================================================

    "hyperthermia": {
        "topic": "Hyperthermia",
        "aliases": [
            "overheating",
            "body too hot",
            "heat exhaustion",
            "heat-related illness",
            "heat stroke",
            "overheated after exercise",
            "heat exposure"
        ],
        "symptoms": [
            "elevated body temperature",
            "heavy sweating",
            "weakness",
            "dizziness",
            "confusion",
            "heat-related collapse"
        ],
        "search_terms": [
            "heat illness",
            "heat exhaustion",
            "heat stroke",
            "heat stress",
            "environmental heat exposure",
            "body temperature regulation"
        ]
    },

    "dehydration": {
        "topic": "Dehydration",
        "aliases": [
            "not drinking enough water",
            "loss of body fluids",
            "very thirsty",
            "dehydrated after vomiting",
            "dehydrated after diarrhoea",
            "fluid loss"
        ],
        "symptoms": [
            "thirst",
            "dry mouth",
            "dark urine",
            "reduced urination",
            "dizziness",
            "weakness"
        ],
        "search_terms": [
            "fluid depletion",
            "body water loss",
            "fluid replacement",
            "dehydration symptoms",
            "fluid imbalance"
        ]
    },

    "hypothermia": {
        "topic": "Hypothermia",
        "aliases": [
            "body temperature too low",
            "extremely cold body",
            "cold exposure",
            "body losing heat",
            "cold-related illness",
            "person freezing"
        ],
        "symptoms": [
            "shivering",
            "cold skin",
            "confusion",
            "drowsiness",
            "poor coordination",
            "reduced responsiveness"
        ],
        "search_terms": [
            "low core body temperature",
            "cold stress",
            "cold exposure",
            "accidental hypothermia",
            "heat loss"
        ]
    },

    "frostbite": {
        "topic": "Frostbite",
        "aliases": [
            "frozen fingers",
            "frozen toes",
            "cold injury to skin",
            "skin frozen by cold",
            "frozen extremities",
            "cold damaged tissue"
        ],
        "symptoms": [
            "numbness",
            "pale skin",
            "waxy skin",
            "hard skin",
            "blistering",
            "tissue damage"
        ],
        "search_terms": [
            "freezing cold injury",
            "localised cold injury",
            "frozen tissue",
            "peripheral frostbite",
            "cold-induced tissue damage"
        ]
    },

    "altitude_sickness": {
        "topic": "Altitude sickness",
        "aliases": [
            "sick after climbing mountain",
            "illness at high altitude",
            "headache in mountains",
            "difficulty breathing at altitude",
            "mountain sickness"
        ],
        "symptoms": [
            "headache",
            "nausea",
            "dizziness",
            "fatigue",
            "breathlessness",
            "sleep disturbance"
        ],
        "search_terms": [
            "acute mountain sickness",
            "high altitude illness",
            "altitude-related illness",
            "hypobaric hypoxia",
            "high altitude exposure"
        ]
    },

    "decompression_illness": {
        "topic": "Decompression illness",
        "aliases": [
            "sick after scuba diving",
            "diving-related illness",
            "decompression sickness",
            "bends",
            "illness after surfacing",
            "diver has joint pain"
        ],
        "symptoms": [
            "joint pain",
            "dizziness",
            "numbness",
            "weakness",
            "breathing difficulties",
            "neurological symptoms"
        ],
        "search_terms": [
            "decompression sickness",
            "diving injury",
            "barotrauma",
            "nitrogen bubbles",
            "diving-related emergency"
        ]
    },

    "motion_sickness": {
        "topic": "Motion sickness",
        "aliases": [
            "travel sickness",
            "car sickness",
            "sea sickness",
            "boat sickness",
            "feeling sick while travelling",
            "vomiting during a journey"
        ],
        "symptoms": [
            "nausea",
            "vomiting",
            "dizziness",
            "sweating",
            "pallor",
            "discomfort during movement"
        ],
        "search_terms": [
            "kinetosis",
            "travel-related nausea",
            "vestibular disturbance",
            "motion-induced nausea"
        ]
    },

    # =====================================================
    # 6. MENTAL DISTRESS
    # =====================================================

    "traumatic_event": {
        "topic": "Traumatic event",
        "aliases": [
            "witnessed an accident",
            "experienced a traumatic incident",
            "distressed after disaster",
            "emotional distress after accident",
            "psychological trauma",
            "upset after frightening event"
        ],
        "symptoms": [
            "emotional distress",
            "fear",
            "confusion",
            "shock response",
            "anxiety",
            "difficulty coping"
        ],
        "search_terms": [
            "psychological first aid",
            "acute stress response",
            "trauma-related distress",
            "emotional support",
            "psychosocial support"
        ]
    },

    "suicidal_ideation": {
        "topic": "Suicidal ideation",
        "aliases": [
            "wants to die",
            "thinking about suicide",
            "talking about ending life",
            "suicidal thoughts",
            "plans to end their life",
            "does not want to live"
        ],
        "symptoms": [
            "suicidal thoughts",
            "hopelessness",
            "expressed intent to die",
            "suicide planning",
            "emotional crisis"
        ],
        "search_terms": [
            "suicide risk",
            "suicidal crisis",
            "suicide prevention",
            "immediate safety",
            "mental health emergency",
            "crisis support"
        ]
    },

    "acute_grief": {
        "topic": "Acute grief",
        "aliases": [
            "lost a loved one",
            "grieving after death",
            "mourning",
            "cannot cope with loss",
            "distressed after bereavement",
            "death of family member"
        ],
        "symptoms": [
            "sadness",
            "crying",
            "emotional pain",
            "disbelief",
            "distress after loss",
            "grief response"
        ],
        "search_terms": [
            "bereavement",
            "acute bereavement",
            "grief reaction",
            "emotional support after loss",
            "psychological first aid"
        ]
    },

    "anxiety_panic": {
        "topic": "Anxiety and panic",
        "aliases": [
            "panic attack",
            "suddenly feeling scared",
            "extreme anxiety",
            "cannot calm down",
            "overwhelming fear",
            "feeling panicked",
            "anxious and shaking"
        ],
        "symptoms": [
            "rapid heartbeat",
            "sweating",
            "trembling",
            "shortness of breath",
            "intense fear",
            "restlessness",
            "feeling of losing control"
        ],
        "search_terms": [
            "acute anxiety",
            "panic episode",
            "panic symptoms",
            "psychological distress",
            "emotional regulation",
            "psychological first aid"
        ]
    }
}

# ---- Query expansion: matching ---------------------------------------------------
import re
import numpy as np

# QE_MODE ("off" | "lexical" | "hybrid") is set in the setup cell
QE_MAX_TOPICS = 2             # most topics used to expand one question
QE_MIN_SCORE = 2              # lexical score needed; one generic symptom (score 1) is not enough
LEXICAL_WEIGHT, SEMANTIC_WEIGHT = 0.40, 0.60
SEMANTIC_THRESHOLD = 0.55     # hybrid: lower similarities count as 0 (untuned)
HYBRID_THRESHOLD = 0.40       # hybrid: minimum combined score (untuned)
QE_MAX_TERMS = 8              # search terms added per topic
QE_EXTRA_CANDIDATES = 10      # most NEW chunks the expanded search may add to the original 20

_WEIGHTS = {"topic": 3, "aliases": 3, "search_terms": 2, "symptoms": 1}   # "avoidance" is never used

def _term_regex(term):
    words = [re.escape(w) for w in term.lower().split()]
    # whole words only ("fits" must not match "benefits", "AED" must not match "paediatric"); optional plural
    return re.compile(r"(?<![a-z0-9])" + r"[\s\-]+".join(words) + r"(?:s|es)?(?![a-z0-9])")

def lexical_points(query, topic_dictionary):
    """Weighted whole-word matches: {topic_id: points}."""
    q = query.lower()
    hits = []                                    # (start, end, topic_id, weight)
    for topic_id, data in topic_dictionary.items():
        best = {}                                # term -> highest weight within this topic
        for field, weight in _WEIGHTS.items():
            values = [data.get("topic", "")] if field == "topic" else data.get(field, [])
            if field == "topic":                 # also accept the singular: "a burn" -> "Burns"
                values = values + [v[:-1] for v in values if v.endswith("s") and not v.endswith("ss")]
            for term in values:
                key = term.lower().strip()
                if key:
                    best[key] = max(weight, best.get(key, 0))
        for term, weight in best.items():
            for m in _term_regex(term).finditer(q):
                hits.append((m.start(), m.end(), topic_id, weight))

    # a shorter match inside a longer one is dropped ("stroke" inside "heat stroke")
    hits = [h for h in hits
            if not any(o[0] <= h[0] and h[1] <= o[1] and (o[1] - o[0]) > (h[1] - h[0]) for o in hits)]

    scores, seen = {}, set()
    for start, end, topic_id, weight in sorted(hits, key=lambda h: -h[3]):
        if (start, end, topic_id) not in seen:
            seen.add((start, end, topic_id))
            scores[topic_id] = scores.get(topic_id, 0) + weight
    return scores

def match_topic(query, topic_dictionary, max_topics=QE_MAX_TOPICS, min_score=QE_MIN_SCORE):
    """Lexical-only matcher. Returns up to max_topics topic ids, best first."""
    scores = lexical_points(query, topic_dictionary)
    ranked = sorted((t for t in scores if scores[t] >= min_score), key=lambda t: -scores[t])
    return ranked[:max_topics]

# ---- Semantic and hybrid matching (reuses the BGE embedder) ----------------------
def init(model, search):
    """Call once with the app's embedder and vector_search."""
    global embedder, vector_search, _QE_IDS, _QE_EMB
    embedder, vector_search = model, search
    _QE_IDS = list(TOPIC_EXPANSION_DICTIONARY)
    _QE_EMB = embedder.encode(
        ["%s. %s" % (d["topic"], ", ".join(d.get("aliases", []) + d.get("symptoms", []) + d.get("search_terms", [])))
         for d in TOPIC_EXPANSION_DICTIONARY.values()],
        normalize_embeddings=True)

def hybrid_scores(query):
    """All topics as (topic_id, lexical, semantic, hybrid), best first."""
    points = lexical_points(query, TOPIC_EXPANSION_DICTIONARY)
    sims = _QE_EMB @ embedder.encode([query], normalize_embeddings=True)[0]
    rows = []
    for topic_id, sim in zip(_QE_IDS, sims):
        lex = min(1.0, points.get(topic_id, 0) / 3)          # one alias or topic-name match = 1.0
        sem = float(sim) if sim >= SEMANTIC_THRESHOLD else 0.0
        rows.append((topic_id, lex, float(sim), LEXICAL_WEIGHT * lex + SEMANTIC_WEIGHT * sem))
    return sorted(rows, key=lambda x: -x[3])

def expand_query(question, mode=None):
    """Returns (expanded_query, topic_ids)."""
    mode = mode or QE_MODE
    if mode == "lexical":
        topic_ids = match_topic(question, TOPIC_EXPANSION_DICTIONARY)
    elif mode == "hybrid":
        topic_ids = [t for t, _, _, h in hybrid_scores(question) if h >= HYBRID_THRESHOLD - 1e-9][:QE_MAX_TOPICS]
    elif mode == "off":
        topic_ids = []
    else:
        raise ValueError(f"Unknown QE_MODE: {mode!r}")
    parts = []
    for t in topic_ids:                                      # term limit is per topic, search terms first
        d = TOPIC_EXPANSION_DICTIONARY[t]
        terms = list(dict.fromkeys(d.get("search_terms", []) + d.get("aliases", [])))[:QE_MAX_TERMS]
        parts.append("%s: %s" % (d["topic"], ", ".join(terms)))
    return " | ".join([question] + parts), topic_ids

def candidate_search(question, mode=None):
    """The original top-20 is always kept; expansion can only ADD chunks to it."""
    mode = mode or QE_MODE
    cand_ids = vector_search(question, CANDIDATES_K)
    expanded, topic_ids = expand_query(question, mode)
    added = []
    if topic_ids:
        have = set(cand_ids)
        added = [i for i in vector_search(expanded, CANDIDATES_K) if i not in have][:QE_EXTRA_CANDIDATES]
    info = {"expanded_query": expanded, "expansion_topics": topic_ids, "expansion_method": mode, "added_ids": added}
    return cand_ids + added, info

