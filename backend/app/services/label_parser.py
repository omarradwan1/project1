"""Service for parsing plant disease labels into plant name and disease type with localization support."""

PLANT_TRANSLATIONS = {
    "ar": {
        "apple": "تفاح",
        "blueberry": "توت أزرق",
        "cherry": "كرز",
        "corn": "ذرة",
        "grape": "عنب",
        "orange": "برتقال",
        "peach": "خوخ",
        "pepper, bell": "فلفل حلو",
        "pepper": "فلفل",
        "potato": "بطاطس",
        "raspberry": "توت العليق",
        "soybean": "فول الصويا",
        "squash": "قرع",
        "strawberry": "فراولة",
        "tomato": "طماطم",
        "unknown": "غير معروف"
    }
}

DISEASE_TRANSLATIONS = {
    "ar": {
        "apple scab": "جرب التفاح",
        "black rot": "العفن الأسود",
        "cedar apple rust": "صدأ تفاح الأرز",
        "healthy": "سليم",
        "powdery mildew": "البياض الدقيقي",
        "cercospora leaf spot gray leaf spot": "بقعة ورقة سيركوسبورا / بقعة رمادية",
        "common rust": "الصدأ الشائع",
        "northern leaf blight": "لفحة أوراق الذرة الشمالية",
        "esca": "مرض إسكا",
        "esca black measles": "مرض إسكا",
        "leaf blight": "لفحة الأوراق",
        "leaf blight isariopsis leaf spot": "لفحة الأوراق",
        "haunglongbing citrus greening": "اخضرار الحمضيات",
        "haunglongbing": "اخضرار الحمضيات",
        "bacterial spot": "البقعة البكتيرية",
        "early blight": "اللفحة المبكرة",
        "late blight": "اللفحة المتأخرة",
        "leaf mold": "عفن الأوراق",
        "septoria leaf spot": "بقعة أوراق السيبتوريا",
        "spider mites": "العنكبوت الأحمر",
        "spider mites two-spotted spider mite": "العنكبوت الأحمر (ذو البقعتين)",
        "two-spotted spider mite": "العنكبوت الأحمر (ذو البقعتين)",
        "target spot": "البقعة المستهدفة",
        "tomato yellow leaf curl virus": "فيروس تجعد أوراق الطماطم الأصفر",
        "yellow leaf curl virus": "فيروس تجعد الأوراق الأصفر",
        "tomato mosaic virus": "فيروس تبرقش الطماطم",
        "mosaic virus": "فيروس التبرقش"
    }
}


def parse_disease_label(label: str, lang: str = "en") -> tuple[str, str]:
    """
    Parse a disease label in the format 'PlantName___DiseaseType' into components.
    
    Args:
        label: Label string like "Apple___healthy" or "Tomato___Late_blight"
        lang: Language code for translation
    
    Returns:
        Tuple of (plant_name, disease_type)
    """
    if "___" not in label:
        return label, label
    
    parts = label.split("___", 1)
    plant_name = parts[0].replace("_", " ").replace("(", "").replace(")", "").strip()
    disease_type = parts[1].replace("_", " ").strip()
    
    if lang == "ar":
        plant_lower = plant_name.lower()
        translated_plant = PLANT_TRANSLATIONS["ar"].get(plant_lower)
        if not translated_plant:
            for key, val in PLANT_TRANSLATIONS["ar"].items():
                if key in plant_lower:
                    translated_plant = val
                    break
        if translated_plant:
            plant_name = translated_plant
            
        disease_lower = disease_type.lower()
        translated_disease = DISEASE_TRANSLATIONS["ar"].get(disease_lower)
        if not translated_disease:
            for key, val in DISEASE_TRANSLATIONS["ar"].items():
                if key in disease_lower:
                    translated_disease = val
                    break
        if translated_disease:
            disease_type = translated_disease
            
    return plant_name, disease_type

