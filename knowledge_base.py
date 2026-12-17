
# ==========================================================
# BOTANIQ - INDIAN PLANT KNOWLEDGE BASE
# Expanded plant catalogue and diagnostic knowledge
# ==========================================================

# Each plant contains:
# - Botanical name
# - Plant category
# - Description
# - Alternative/common names

PLANT_DATA = [

    # ------------------------------------------------------
    # FLOWERING AND ORNAMENTAL PLANTS
    # ------------------------------------------------------

    ("Rose", "Rosa spp.", "Flowering Plant", "Popular flowering garden shrub.", ["Gulab"]),
    ("Hibiscus", "Hibiscus rosa-sinensis", "Flowering Plant", "Tropical flowering shrub.", ["Gudhal", "Jaswand"]),
    ("Jasmine", "Jasminum sambac", "Flowering Plant", "Fragrant flowering plant.", ["Mogra", "Chameli", "Mallika"]),
    ("Marigold", "Tagetes erecta", "Flowering Plant", "Common ornamental flowering plant.", ["Genda"]),
    ("Bougainvillea", "Bougainvillea spp.", "Flowering Plant", "Colourful climbing ornamental shrub.", ["Paper Flower"]),
    ("Periwinkle", "Catharanthus roseus", "Flowering Plant", "Hardy flowering garden plant.", ["Sadabahar"]),
    ("Chrysanthemum", "Chrysanthemum morifolium", "Flowering Plant", "Popular seasonal flowering plant.", ["Guldaudi"]),
    ("Dahlia", "Dahlia pinnata", "Flowering Plant", "Decorative flowering garden plant.", []),
    ("Petunia", "Petunia hybrida", "Flowering Plant", "Popular winter flowering plant.", []),
    ("Zinnia", "Zinnia elegans", "Flowering Plant", "Bright seasonal flowering plant.", []),
    ("Sunflower", "Helianthus annuus", "Flowering Plant", "Large flowering plant.", []),
    ("Lily", "Lilium spp.", "Flowering Plant", "Ornamental flowering plant.", []),
    ("Peace Lily", "Spathiphyllum wallisii", "Indoor Plant", "Indoor plant with white flowers.", []),
    ("Orchid", "Orchidaceae", "Flowering Plant", "Diverse family of ornamental flowering plants.", []),
    ("Ixora", "Ixora coccinea", "Flowering Plant", "Tropical flowering shrub.", ["Rugmini"]),
    ("Plumeria", "Plumeria rubra", "Flowering Plant", "Fragrant tropical flowering tree.", ["Champa"]),
    ("Night Jasmine", "Nyctanthes arbor-tristis", "Flowering Plant", "Fragrant night-flowering plant.", ["Parijat", "Harsingar"]),
    ("Rangoon Creeper", "Combretum indicum", "Flowering Plant", "Fragrant climbing flowering plant.", ["Madhumalti"]),
    ("Aparajita", "Clitoria ternatea", "Flowering Plant", "Blue or white flowering climber.", ["Butterfly Pea"]),
    ("Kalanchoe", "Kalanchoe blossfeldiana", "Flowering Plant", "Succulent flowering ornamental.", []),
    ("Anthurium", "Anthurium andraeanum", "Flowering Plant", "Tropical ornamental plant.", []),
    ("Gerbera", "Gerbera jamesonii", "Flowering Plant", "Popular decorative flowering plant.", []),
    ("Balsam", "Impatiens balsamina", "Flowering Plant", "Seasonal flowering plant.", ["Gulmehndi"]),
    ("Cosmos", "Cosmos bipinnatus", "Flowering Plant", "Easy-growing ornamental flower.", []),
    ("Portulaca", "Portulaca grandiflora", "Flowering Plant", "Heat-tolerant flowering plant.", ["Moss Rose"]),
    ("Tuberose", "Agave amica", "Flowering Plant", "Fragrant flowering plant.", ["Rajnigandha"]),
    ("Gladiolus", "Gladiolus spp.", "Flowering Plant", "Ornamental flowering plant.", []),
    ("Snapdragon", "Antirrhinum majus", "Flowering Plant", "Cool-season flowering plant.", []),
    ("Adenium", "Adenium obesum", "Flowering Plant", "Ornamental desert rose.", ["Desert Rose"]),
    ("Allamanda", "Allamanda cathartica", "Flowering Plant", "Tropical flowering climber.", []),

    # ------------------------------------------------------
    # INDOOR AND FOLIAGE PLANTS
    # ------------------------------------------------------

    ("Money Plant", "Epipremnum aureum", "Indoor Plant", "Popular indoor climbing foliage plant.", ["Pothos", "Devils Ivy"]),
    ("Snake Plant", "Dracaena trifasciata", "Indoor Plant", "Hardy indoor foliage plant.", ["Sansevieria"]),
    ("Areca Palm", "Dypsis lutescens", "Indoor Plant", "Popular indoor and outdoor palm.", []),
    ("Spider Plant", "Chlorophytum comosum", "Indoor Plant", "Easy-growing indoor foliage plant.", []),
    ("ZZ Plant", "Zamioculcas zamiifolia", "Indoor Plant", "Drought-tolerant indoor plant.", ["Zanzibar Gem"]),
    ("Rubber Plant", "Ficus elastica", "Indoor Plant", "Large-leaved ornamental plant.", []),
    ("Monstera", "Monstera deliciosa", "Indoor Plant", "Tropical climbing foliage plant.", ["Swiss Cheese Plant"]),
    ("Philodendron", "Philodendron spp.", "Indoor Plant", "Popular tropical foliage plant.", []),
    ("Aglaonema", "Aglaonema commutatum", "Indoor Plant", "Colourful indoor foliage plant.", ["Chinese Evergreen"]),
    ("Dieffenbachia", "Dieffenbachia seguine", "Indoor Plant", "Decorative indoor foliage plant.", ["Dumb Cane"]),
    ("Croton", "Codiaeum variegatum", "Indoor Plant", "Colourful ornamental foliage plant.", []),
    ("Dracaena", "Dracaena spp.", "Indoor Plant", "Popular ornamental foliage plant.", []),
    ("Boston Fern", "Nephrolepis exaltata", "Indoor Plant", "Fern commonly grown indoors.", []),
    ("Bird of Paradise", "Strelitzia reginae", "Indoor Plant", "Tropical ornamental foliage plant.", []),
    ("Calathea", "Goeppertia spp.", "Indoor Plant", "Decorative patterned foliage plant.", []),
    ("Prayer Plant", "Maranta leuconeura", "Indoor Plant", "Decorative indoor foliage plant.", []),
    ("Syngonium", "Syngonium podophyllum", "Indoor Plant", "Popular climbing foliage plant.", ["Arrowhead Plant"]),
    ("Lucky Bamboo", "Dracaena sanderiana", "Indoor Plant", "Popular indoor ornamental plant.", []),
    ("Fiddle Leaf Fig", "Ficus lyrata", "Indoor Plant", "Large-leaved ornamental plant.", []),
    ("Peperomia", "Peperomia obtusifolia", "Indoor Plant", "Compact indoor foliage plant.", []),
    ("English Ivy", "Hedera helix", "Indoor Plant", "Climbing and trailing foliage plant.", []),
    ("Ponytail Palm", "Beaucarnea recurvata", "Indoor Plant", "Drought-tolerant ornamental plant.", []),
    ("Chinese Money Plant", "Pilea peperomioides", "Indoor Plant", "Decorative round-leaved indoor plant.", ["Pilea"]),
    ("Coleus", "Coleus scutellarioides", "Indoor Plant", "Colourful ornamental foliage plant.", ["Painted Nettle"]),
    ("Alocasia", "Alocasia spp.", "Indoor Plant", "Tropical ornamental foliage plant.", ["Elephant Ear"]),
    ("Pilea", "Pilea spp.", "Indoor Plant", "Decorative foliage plant.", []),

    # ------------------------------------------------------
    # SUCCULENTS AND CACTI
    # ------------------------------------------------------

    ("Aloe Vera", "Aloe vera", "Medicinal Plant", "Succulent with fleshy medicinal leaves.", ["Ghritkumari"]),
    ("Jade Plant", "Crassula ovata", "Succulent", "Popular succulent houseplant.", ["Lucky Plant"]),
    ("Echeveria", "Echeveria spp.", "Succulent", "Rosette-forming ornamental succulent.", []),
    ("Haworthia", "Haworthia spp.", "Succulent", "Compact ornamental succulent.", []),
    ("Cactus", "Cactaceae", "Cactus", "Family of drought-adapted plants.", []),
    ("Christmas Cactus", "Schlumbergera spp.", "Succulent", "Seasonal flowering cactus.", []),
    ("Pencil Cactus", "Euphorbia tirucalli", "Succulent", "Branching ornamental succulent.", []),
    ("Sedum", "Sedum spp.", "Succulent", "Low-maintenance succulent.", []),
    ("Agave", "Agave spp.", "Succulent", "Drought-tolerant ornamental plant.", []),
    ("Burro's Tail", "Sedum morganianum", "Succulent", "Trailing ornamental succulent.", []),

    # ------------------------------------------------------
    # MEDICINAL AND AROMATIC PLANTS
    # ------------------------------------------------------

    ("Tulsi", "Ocimum tenuiflorum", "Medicinal Plant", "Commonly grown aromatic medicinal herb.", ["Holy Basil", "Basil"]),
    ("Neem", "Azadirachta indica", "Medicinal Tree", "Traditional medicinal and shade tree.", ["Nim"]),
    ("Ashwagandha", "Withania somnifera", "Medicinal Plant", "Traditional medicinal herb.", ["Indian Ginseng"]),
    ("Giloy", "Tinospora cordifolia", "Medicinal Plant", "Traditional climbing medicinal plant.", ["Guduchi"]),
    ("Brahmi", "Bacopa monnieri", "Medicinal Plant", "Small medicinal herb.", []),
    ("Shatavari", "Asparagus racemosus", "Medicinal Plant", "Traditional medicinal plant.", []),
    ("Lemongrass", "Cymbopogon citratus", "Herb", "Aromatic grass used in beverages.", []),
    ("Mint", "Mentha spicata", "Herb", "Aromatic culinary herb.", ["Pudina"]),
    ("Spearmint", "Mentha spicata", "Herb", "Aromatic mint herb.", []),
    ("Peppermint", "Mentha × piperita", "Herb", "Aromatic herb.", []),
    ("Lavender", "Lavandula angustifolia", "Herb", "Fragrant ornamental herb.", []),
    ("Rosemary", "Salvia rosmarinus", "Herb", "Aromatic culinary herb.", []),
    ("Thyme", "Thymus vulgaris", "Herb", "Aromatic culinary herb.", []),
    ("Oregano", "Origanum vulgare", "Herb", "Aromatic culinary herb.", []),
    ("Sage", "Salvia officinalis", "Herb", "Aromatic herb.", []),
    ("Stevia", "Stevia rebaudiana", "Medicinal Plant", "Plant with naturally sweet leaves.", []),
    ("Insulin Plant", "Costus igneus", "Medicinal Plant", "Ornamental medicinal plant.", ["Spiral Flag"]),
    ("Patharchatta", "Kalanchoe pinnata", "Medicinal Plant", "Succulent medicinal plant.", ["Bryophyllum"]),
    ("Kalmegh", "Andrographis paniculata", "Medicinal Plant", "Traditional medicinal herb.", []),
    ("Vasaka", "Justicia adhatoda", "Medicinal Plant", "Traditional medicinal shrub.", ["Adulsa"]),
    ("Amla", "Phyllanthus emblica", "Fruit Tree", "Indian gooseberry tree.", ["Indian Gooseberry"]),
    ("Bael", "Aegle marmelos", "Fruit Tree", "Traditional fruit and medicinal tree.", ["Bel"]),
    ("Arjun Tree", "Terminalia arjuna", "Medicinal Tree", "Large traditional medicinal tree.", []),
    ("Moringa", "Moringa oleifera", "Medicinal Tree", "Nutritious multipurpose tree.", ["Drumstick Tree", "Sahjan"]),
    ("Shankhpushpi", "Convolvulus pluricaulis", "Medicinal Plant", "Traditional medicinal herb.", []),

    # ------------------------------------------------------
    # FRUIT PLANTS AND TREES
    # ------------------------------------------------------

    ("Mango", "Mangifera indica", "Fruit Tree", "Major tropical fruit tree.", ["Aam"]),
    ("Guava", "Psidium guajava", "Fruit Tree", "Common tropical fruit tree.", ["Amrood"]),
    ("Papaya", "Carica papaya", "Fruit Plant", "Fast-growing tropical fruit plant.", ["Papita"]),
    ("Banana", "Musa spp.", "Fruit Plant", "Common tropical fruit plant.", ["Kela"]),
    ("Pomegranate", "Punica granatum", "Fruit Plant", "Fruit-bearing shrub or small tree.", ["Anar"]),
    ("Lemon", "Citrus limon", "Fruit Plant", "Citrus fruit tree.", ["Nimbu"]),
    ("Sweet Lime", "Citrus limetta", "Fruit Tree", "Citrus fruit tree.", ["Mosambi"]),
    ("Orange", "Citrus sinensis", "Fruit Tree", "Citrus fruit tree.", ["Santra"]),
    ("Grapes", "Vitis vinifera", "Fruit Plant", "Climbing fruit vine.", ["Angoor"]),
    ("Watermelon", "Citrullus lanatus", "Fruit Plant", "Warm-season fruit crop.", ["Tarbooz"]),
    ("Muskmelon", "Cucumis melo", "Fruit Plant", "Warm-season fruit crop.", ["Kharbooja"]),
    ("Jackfruit", "Artocarpus heterophyllus", "Fruit Tree", "Large tropical fruit tree.", ["Kathal"]),
    ("Coconut", "Cocos nucifera", "Fruit Tree", "Tropical palm.", ["Nariyal"]),
    ("Pineapple", "Ananas comosus", "Fruit Plant", "Tropical fruit plant.", ["Ananas"]),
    ("Custard Apple", "Annona squamosa", "Fruit Tree", "Tropical fruit-bearing tree.", ["Sitaphal", "Sharifa"]),
    ("Sapota", "Manilkara zapota", "Fruit Tree", "Tropical fruit tree.", ["Chikoo"]),
    ("Ber", "Ziziphus mauritiana", "Fruit Tree", "Hardy fruit-bearing tree.", ["Indian Jujube"]),
    ("Jamun", "Syzygium cumini", "Fruit Tree", "Tropical fruit tree.", ["Java Plum"]),
    ("Litchi", "Litchi chinensis", "Fruit Tree", "Subtropical fruit tree.", ["Lychee"]),
    ("Dragon Fruit", "Selenicereus undatus", "Fruit Plant", "Climbing cactus fruit crop.", ["Pitaya"]),
    ("Strawberry", "Fragaria × ananassa", "Fruit Plant", "Cool-season fruit crop.", []),
    ("Fig", "Ficus carica", "Fruit Tree", "Fruit-bearing tree.", ["Anjeer"]),
    ("Mulberry", "Morus alba", "Fruit Tree", "Fruit-bearing tree.", ["Shahtoot"]),
    ("Peach", "Prunus persica", "Fruit Tree", "Temperate fruit tree.", ["Aadoo"]),
    ("Plum", "Prunus domestica", "Fruit Tree", "Temperate fruit tree.", ["Aloo Bukhara"]),
    ("Apple", "Malus domestica", "Fruit Tree", "Temperate fruit tree.", ["Seb"]),
    ("Pear", "Pyrus communis", "Fruit Tree", "Temperate fruit tree.", ["Nashpati"]),
    ("Apricot", "Prunus armeniaca", "Fruit Tree", "Temperate fruit tree.", ["Khubani"]),
    ("Avocado", "Persea americana", "Fruit Tree", "Subtropical fruit tree.", []),
    ("Passion Fruit", "Passiflora edulis", "Fruit Plant", "Climbing fruit vine.", ["Krishna Phal"]),
    ("Indian Gooseberry", "Phyllanthus emblica", "Fruit Tree", "Traditional Indian fruit tree.", ["Amla"]),

    # ------------------------------------------------------
    # VEGETABLE PLANTS
    # ------------------------------------------------------

    ("Tomato", "Solanum lycopersicum", "Vegetable", "Common vegetable crop.", ["Tamatar"]),
    ("Potato", "Solanum tuberosum", "Vegetable", "Major tuber crop.", ["Aloo"]),
    ("Onion", "Allium cepa", "Vegetable", "Common bulb vegetable.", ["Pyaz"]),
    ("Garlic", "Allium sativum", "Vegetable", "Common bulb and spice crop.", ["Lahsun"]),
    ("Brinjal", "Solanum melongena", "Vegetable", "Common vegetable crop.", ["Eggplant", "Baingan"]),
    ("Chilli", "Capsicum annuum", "Vegetable", "Common spicy vegetable crop.", ["Mirchi"]),
    ("Capsicum", "Capsicum annuum", "Vegetable", "Sweet pepper vegetable crop.", ["Bell Pepper", "Shimla Mirch"]),
    ("Cucumber", "Cucumis sativus", "Vegetable", "Climbing vegetable crop.", ["Kheera"]),
    ("Bottle Gourd", "Lagenaria siceraria", "Vegetable", "Common climbing vegetable.", ["Lauki", "Doodhi"]),
    ("Bitter Gourd", "Momordica charantia", "Vegetable", "Climbing vegetable crop.", ["Karela"]),
    ("Ridge Gourd", "Luffa acutangula", "Vegetable", "Climbing vegetable crop.", ["Turai"]),
    ("Sponge Gourd", "Luffa aegyptiaca", "Vegetable", "Climbing vegetable crop.", ["Gilki"]),
    ("Pumpkin", "Cucurbita moschata", "Vegetable", "Creeping vegetable crop.", ["Kaddu"]),
    ("Ash Gourd", "Benincasa hispida", "Vegetable", "Climbing vegetable crop.", ["Petha"]),
    ("Snake Gourd", "Trichosanthes cucumerina", "Vegetable", "Climbing vegetable crop.", ["Chichinda"]),
    ("Okra", "Abelmoschus esculentus", "Vegetable", "Warm-season vegetable crop.", ["Bhindi"]),
    ("Cauliflower", "Brassica oleracea var. botrytis", "Vegetable", "Cool-season vegetable crop.", ["Phool Gobhi"]),
    ("Cabbage", "Brassica oleracea var. capitata", "Vegetable", "Cool-season leafy vegetable.", ["Patta Gobhi"]),
    ("Broccoli", "Brassica oleracea var. italica", "Vegetable", "Cool-season vegetable crop.", []),
    ("Spinach", "Spinacia oleracea", "Vegetable", "Leafy green vegetable.", ["Palak"]),
    ("Fenugreek", "Trigonella foenum-graecum", "Vegetable", "Leafy vegetable and spice.", ["Methi"]),
    ("Amaranth", "Amaranthus tricolor", "Vegetable", "Leafy vegetable.", ["Chaulai"]),
    ("Lettuce", "Lactuca sativa", "Vegetable", "Leafy salad vegetable.", []),
    ("Radish", "Raphanus sativus", "Vegetable", "Root vegetable.", ["Mooli"]),
    ("Carrot", "Daucus carota", "Vegetable", "Root vegetable.", ["Gajar"]),
    ("Beetroot", "Beta vulgaris", "Vegetable", "Root vegetable.", ["Chukandar"]),
    ("Turnip", "Brassica rapa", "Vegetable", "Root vegetable.", ["Shalgam"]),
    ("Peas", "Pisum sativum", "Vegetable", "Cool-season legume vegetable.", ["Matar"]),
    ("French Beans", "Phaseolus vulgaris", "Vegetable", "Climbing or bush vegetable crop.", []),
    ("Cluster Beans", "Cyamopsis tetragonoloba", "Vegetable", "Warm-season vegetable crop.", ["Guar"]),
    ("Drumstick", "Moringa oleifera", "Vegetable", "Multipurpose vegetable tree.", ["Sahjan"]),
    ("Sweet Corn", "Zea mays", "Vegetable", "Edible maize crop.", ["Makka"]),
    ("Spring Onion", "Allium fistulosum", "Vegetable", "Leafy bulb vegetable.", ["Hara Pyaz"]),

    # ------------------------------------------------------
    # HERBS, SPICES AND CULINARY PLANTS
    # ------------------------------------------------------

    ("Coriander", "Coriandrum sativum", "Herb", "Common culinary herb.", ["Dhaniya"]),
    ("Curry Leaf", "Murraya koenigii", "Herb", "Aromatic culinary plant.", ["Kadi Patta"]),
    ("Ginger", "Zingiber officinale", "Spice", "Common underground spice crop.", ["Adrak"]),
    ("Turmeric", "Curcuma longa", "Spice", "Common underground spice crop.", ["Haldi"]),
    ("Cardamom", "Elettaria cardamomum", "Spice", "Aromatic spice crop.", ["Elaichi"]),
    ("Black Pepper", "Piper nigrum", "Spice", "Climbing spice crop.", ["Kali Mirch"]),
    ("Clove", "Syzygium aromaticum", "Spice", "Tropical spice tree.", ["Laung"]),
    ("Cinnamon", "Cinnamomum verum", "Spice", "Aromatic spice tree.", ["Dalchini"]),
    ("Cumin", "Cuminum cyminum", "Spice", "Common spice crop.", ["Jeera"]),
    ("Fennel", "Foeniculum vulgare", "Spice", "Aromatic herb and spice.", ["Saunf"]),
    ("Mustard", "Brassica juncea", "Spice", "Oilseed and leafy crop.", ["Sarson"]),
    ("Carom", "Trachyspermum ammi", "Spice", "Aromatic spice plant.", ["Ajwain"]),
    ("Dill", "Anethum graveolens", "Herb", "Aromatic culinary herb.", ["Sowa"]),
    ("Parsley", "Petroselinum crispum", "Herb", "Culinary leafy herb.", []),
    ("Basil", "Ocimum basilicum", "Herb", "Aromatic culinary herb.", ["Sweet Basil"]),
    ("Lemongrass", "Cymbopogon citratus", "Herb", "Aromatic grass.", []),
    ("Saffron", "Crocus sativus", "Spice", "High-value spice crop.", ["Kesar"]),
    ("Vanilla", "Vanilla planifolia", "Spice", "Climbing orchid used as a spice.", []),

    # ------------------------------------------------------
    # TREES, SHADE PLANTS AND SHRUBS
    # ------------------------------------------------------

    ("Banyan", "Ficus benghalensis", "Tree", "Large native Indian shade tree.", ["Bargad"]),
    ("Peepal", "Ficus religiosa", "Tree", "Large sacred and shade tree.", ["Sacred Fig"]),
    ("Ashoka", "Saraca asoca", "Tree", "Ornamental and traditional medicinal tree.", []),
    ("False Ashoka", "Monoon longifolium", "Tree", "Tall ornamental avenue tree.", ["Polyalthia"]),
    ("Gulmohar", "Delonix regia", "Tree", "Ornamental flowering shade tree.", ["Flame Tree"]),
    ("Amaltas", "Cassia fistula", "Tree", "Yellow flowering ornamental tree.", ["Golden Shower"]),
    ("Kachnar", "Bauhinia variegata", "Tree", "Flowering ornamental tree.", []),
    ("Arjun", "Terminalia arjuna", "Tree", "Large native Indian tree.", []),
    ("Shisham", "Dalbergia sissoo", "Tree", "Valuable deciduous timber tree.", ["Indian Rosewood"]),
    ("Teak", "Tectona grandis", "Tree", "Important timber tree.", ["Sagwan"]),
    ("Sal", "Shorea robusta", "Tree", "Important native forest tree.", []),
    ("Sandalwood", "Santalum album", "Tree", "Aromatic timber tree.", ["Chandan"]),
    ("Kadamba", "Neolamarckia cadamba", "Tree", "Tropical flowering tree.", []),
    ("Eucalyptus", "Eucalyptus spp.", "Tree", "Fast-growing tree.", ["Safeda"]),
    ("Silver Oak", "Grevillea robusta", "Tree", "Ornamental shade tree.", []),
    ("Subabul", "Leucaena leucocephala", "Tree", "Fast-growing multipurpose tree.", []),
    ("Bamboo", "Bambusoideae", "Tree", "Fast-growing woody grass.", []),
    ("Madhuca", "Madhuca longifolia", "Tree", "Native multipurpose Indian tree.", ["Mahua"]),
    ("Karanj", "Pongamia pinnata", "Tree", "Native shade and oilseed tree.", ["Indian Beech"]),
    ("Siris", "Albizia lebbeck", "Tree", "Large shade tree.", []),
    ("Kadipatta Tree", "Murraya koenigii", "Tree", "Aromatic culinary shrub or small tree.", ["Curry Leaf Tree"]),

    # ------------------------------------------------------
    # FIELD CROPS AND OTHER COMMON PLANTS
    # ------------------------------------------------------

    ("Rice", "Oryza sativa", "Field Crop", "Major cereal crop.", ["Paddy", "Dhan"]),
    ("Wheat", "Triticum aestivum", "Field Crop", "Major cereal crop.", ["Gehu"]),
    ("Maize", "Zea mays", "Field Crop", "Important cereal crop.", ["Corn"]),
    ("Sugarcane", "Saccharum officinarum", "Field Crop", "Major commercial crop.", ["Ganna"]),
    ("Cotton", "Gossypium spp.", "Field Crop", "Important fibre crop.", ["Kapas"]),
    ("Groundnut", "Arachis hypogaea", "Field Crop", "Important oilseed crop.", ["Peanut", "Moongphali"]),
    ("Soybean", "Glycine max", "Field Crop", "Important oilseed and pulse crop.", ["Soya"]),
    ("Chickpea", "Cicer arietinum", "Field Crop", "Common pulse crop.", ["Chana"]),
    ("Pigeon Pea", "Cajanus cajan", "Field Crop", "Common pulse crop.", ["Arhar", "Tur Dal"]),
    ("Green Gram", "Vigna radiata", "Field Crop", "Common pulse crop.", ["Moong"]),
    ("Black Gram", "Vigna mungo", "Field Crop", "Common pulse crop.", ["Urad"]),
    ("Lentil", "Lens culinaris", "Field Crop", "Common pulse crop.", ["Masoor"]),
    ("Mustard Greens", "Brassica juncea", "Vegetable", "Leafy vegetable crop.", ["Sarson Saag"]),
    ("Jute", "Corchorus capsularis", "Field Crop", "Important fibre crop.", []),
    ("Pearl Millet", "Cenchrus americanus", "Field Crop", "Drought-tolerant cereal crop.", ["Bajra"]),
    ("Sorghum", "Sorghum bicolor", "Field Crop", "Cereal and fodder crop.", ["Jowar"]),
    ("Finger Millet", "Eleusine coracana", "Field Crop", "Nutritious cereal crop.", ["Ragi"]),
    ("Foxtail Millet", "Setaria italica", "Field Crop", "Traditional millet crop.", ["Kangni"]),
    ("Sesame", "Sesamum indicum", "Field Crop", "Oilseed crop.", ["Til"]),
    ("Sunhemp", "Crotalaria juncea", "Field Crop", "Fibre and green manure crop.", ["Sunn Hemp"]),
]


# ==========================================================
# BUILD THE MAIN PLANT DATABASE
# ==========================================================

PLANTS = {}

for name, botanical_name, category, description, aliases in PLANT_DATA:
    PLANTS[name] = {
        "type": category,
        "category": category,
        "botanical_name": botanical_name,
        "description": description,
        "aliases": aliases
    }


# ==========================================================
# PLANT SEARCH HELPER
# ==========================================================

def search_plants(query, limit=20):
    """
    Search plants using common names, botanical names,
    categories and alternative names.
    Supports partial text matching.
    """

    query = query.strip().lower()

    if not query:
        return []

    matches = []

    for name, details in PLANTS.items():

        common_name = name.lower()
        botanical_name = details["botanical_name"].lower()
        category = details["category"].lower()

        aliases = [
            alias.lower()
            for alias in details["aliases"]
        ]

        if common_name.startswith(query):
            priority = 0

        elif any(alias.startswith(query) for alias in aliases):
            priority = 1

        elif botanical_name.startswith(query):
            priority = 2

        elif query in common_name:
            priority = 3

        elif any(query in alias for alias in aliases):
            priority = 4

        elif query in botanical_name or query in category:
            priority = 5

        else:
            continue

        matches.append((priority, name))

    matches.sort(key=lambda item: (item[0], item[1]))

    return [
        name for _, name in matches[:limit]
    ]


# ==========================================================
# 2. SYMPTOM INFORMATION
# ==========================================================

SYMPTOMS = {
    "yellow_leaves": "Yellow leaves",
    "brown_spots": "Brown spots on leaves",
    "white_powder": "White powder on leaves",
    "wilting": "Drooping or wilting leaves",
    "slow_growth": "Slow growth",
    "wet_soil": "Soil remains wet",
    "dry_soil": "Soil is very dry",
    "brown_edges": "Brown or crispy leaf edges",
    "leaf_curl": "Curling leaves"
}


# ==========================================================
# 3. PLANT HEALTH KNOWLEDGE
# Existing diagnostic rules are preserved.
# Do not assume these rules apply to every plant.
# ==========================================================

DISEASE_RULES = [

    {
        "name": "Possible Overwatering",

        "plants": [
            "Tomato", "Rose",
            "Money Plant", "Hibiscus"
        ],

        "symptoms": [
            "yellow_leaves",
            "wet_soil",
            "wilting"
        ],

        "explanation":
            "Yellow leaves and wilting with persistently wet "
            "soil may indicate overwatering.",

        "care": [
            "Check soil moisture before watering again.",
            "Ensure the pot has drainage holes.",
            "Allow excess water to drain.",
            "Check for possible root damage."
        ]
    },

    {
        "name": "Possible Underwatering",

        "plants": [
            "Tomato", "Rose",
            "Money Plant", "Hibiscus"
        ],

        "symptoms": [
            "dry_soil",
            "wilting",
            "brown_edges"
        ],

        "explanation":
            "Dry soil combined with wilting and brown edges "
            "may indicate insufficient watering.",

        "care": [
            "Check the moisture of the soil.",
            "Water when the plant needs it.",
            "Avoid exposing the plant to excessive heat.",
            "Ensure proper drainage."
        ]
    },

    {
        "name": "Possible Fungal Leaf Spot",

        "plants": [
            "Tomato", "Rose", "Hibiscus"
        ],

        "symptoms": [
            "brown_spots",
            "yellow_leaves",
            "leaf_curl"
        ],

        "explanation":
            "Brown spots and yellowing may be associated "
            "with leaf spot diseases.",

        "care": [
            "Remove badly affected fallen leaves.",
            "Avoid wetting leaves during watering.",
            "Provide adequate airflow.",
            "Monitor whether the spots spread."
        ]
    },

    {
        "name": "Possible Powdery Mildew",

        "plants": [
            "Tomato", "Rose", "Hibiscus"
        ],

        "symptoms": [
            "white_powder",
            "leaf_curl",
            "slow_growth"
        ],

        "explanation":
            "A white powder-like coating may indicate "
            "powdery mildew.",

        "care": [
            "Inspect the affected leaves.",
            "Remove severely affected leaves where appropriate.",
            "Improve airflow around the plant.",
            "Seek expert advice if symptoms spread."
        ]
    },

    {
        "name": "Possible Nutrient Stress",

        "plants": [
            "Tomato", "Rose",
            "Money Plant", "Hibiscus"
        ],

        "symptoms": [
            "yellow_leaves",
            "slow_growth",
            "brown_edges"
        ],

        "explanation":
            "Yellow leaves and slow growth may be related "
            "to nutrient stress or other growing conditions.",

        "care": [
            "Check watering and lighting conditions.",
            "Review the quality of the growing medium.",
            "Use suitable fertiliser according to its label.",
            "Avoid excessive fertiliser application."
        ]
    }

]


# ==========================================================
# 4. DATABASE INFORMATION
# ==========================================================

PLANT_COUNT = len(PLANTS)

PLANT_CATEGORIES = sorted(
    set(
        details["category"]
        for details in PLANTS.values()
    )
)


if __name__ == "__main__":

    print("====================================")
    print("       BOTANIQ PLANT DATABASE")
    print("====================================")

    print(f"Total plants: {PLANT_COUNT}")

    print("\nAvailable categories:")

    for category in PLANT_CATEGORIES:
        count = sum(
            1 for details in PLANTS.values()
            if details["category"] == category
        )
        print(f"- {category}: {count}")

    print("\nSearch test: 'tul'")

    for plant in search_plants("tul"):
        print("-", plant)

    print("\nDatabase loaded successfully!")
