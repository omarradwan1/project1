DEFAULT_RECOMMENDATION = "\n".join([
    "Immediate: isolate the affected plant or row, remove heavily damaged leaves, and disinfect tools after handling.",
    "Next 7 days: reduce leaf wetness, improve airflow, and use a crop-approved treatment selected from your local extension guidance.",
    "Monitor: re-check new growth every 48 to 72 hours and escalate if lesions continue to expand.",
])

LABEL_ALIASES: dict[str, tuple[str, ...]] = {
    "healthy": ("healthy",),
    "apple_scab": ("apple_scab", "apple___apple_scab"),
    "cedar_apple_rust": ("cedar_apple_rust", "cedarapple_rust"),
    "black_rot": ("black_rot", "blackrot"),
    "powdery_mildew": ("powdery_mildew", "powderymildew"),
    "early_blight": ("early_blight", "earlyblight"),
    "late_blight": ("late_blight", "lateblight"),
    "leaf_blight": ("leaf_blight", "leafblight"),
    "leaf_scorch": ("leaf_scorch", "leafscorch"),
    "leaf_mold": ("leaf_mold", "leafmold", "black_leaf_mold", "cercospora_leaf_mold"),
    "septoria_leaf_spot": ("septoria_leaf_spot", "septorialeafspot", "septoria"),
    "target_spot": ("target_spot", "targetspot"),
    "bacterial_spot": ("bacterial_spot", "bacterialspot"),
    "mosaic_virus": ("mosaic_virus", "tomato_mosaic_virus", "tomatomosaicvirus"),
    "yellow_leaf_curl_virus": (
        "yellow_leaf_curl_virus",
        "tomato_yellow_leaf_curl_virus",
        "yellowleafcurlvirus",
        "leafcurlvirus",
    ),
    "spider_mites": (
        "spider_mites",
        "spidermites",
        "two_spotted_spider_mite",
        "twospotted_spider_mite",
    ),
    "haunglongbing": ("haunglongbing", "huanglongbing", "citrus_greening"),
    "common_rust": ("common_rust", "commonrust"),
    "northern_leaf_blight": ("northern_leaf_blight", "northernleafblight"),
    "cercospora_leaf_spot": ("cercospora_leaf_spot", "gray_leaf_spot", "grayleafspot"),
    "esca": ("esca",),
}

TREATMENT_MAP: dict[str, str] = {
    "healthy": "\n".join([
        "Immediate: no disease signal is dominant; keep the plant in production and avoid unnecessary chemical treatment.",
        "Next 7 days: maintain even irrigation, good airflow, and balanced nutrition to avoid stress-related outbreaks.",
        "Monitor: inspect new leaves weekly for spotting, yellowing, mildew, or insect feeding.",
    ]),
    "apple_scab": "\n".join([
        "Immediate: remove fallen leaves and heavily infected foliage because apple scab overwinters in debris.",
        "Next 7 days: prune dense interior growth and apply a labeled protectant fungicide before or during wet periods.",
        "Monitor: watch fresh leaves and fruit for new olive-brown lesions after rainfall events.",
    ]),
    "cedar_apple_rust": "\n".join([
        "Immediate: remove badly infected leaves when feasible and reduce nearby alternate host pressure such as juniper galls.",
        "Next 7 days: protect new apple growth with a locally approved rust fungicide during active wet weather.",
        "Monitor: look for bright orange lesions and renewed spore activity after rain.",
    ]),
    "black_rot": "\n".join([
        "Immediate: prune infected shoots, fruit, and leaves well below visible symptoms and sanitize tools between cuts.",
        "Next 7 days: improve canopy ventilation and maintain a preventive fungicide program if weather remains humid.",
        "Monitor: inspect clusters and foliage twice weekly for expanding dark lesions or mummified fruit.",
    ]),
    "powdery_mildew": "\n".join([
        "Immediate: remove the most infected leaves and reduce shaded, stagnant canopy zones.",
        "Next 7 days: avoid excess nitrogen, avoid overhead irrigation, and apply sulfur or potassium bicarbonate where label-approved.",
        "Monitor: check new shoots for white powdery growth because fresh tissue is most vulnerable.",
    ]),
    "early_blight": "\n".join([
        "Immediate: remove the lowest infected leaves to limit spore splash from soil onto healthy tissue.",
        "Next 7 days: mulch exposed soil, water at the base, and begin or tighten a labeled protectant fungicide schedule.",
        "Monitor: track concentric ring lesions on older leaves and any upward movement through the canopy.",
    ]),
    "late_blight": "\n".join([
        "Immediate: isolate affected plants quickly and remove aggressively infected tissue because late blight can spread fast in cool, wet conditions.",
        "Next 7 days: avoid overhead watering and apply a late-blight-labeled fungicide immediately if local guidance recommends it.",
        "Monitor: inspect surrounding plants daily for water-soaked lesions, stem infections, and rapid canopy collapse.",
    ]),
    "leaf_blight": "\n".join([
        "Immediate: remove heavily blighted leaves and clear infected residue from the growing area.",
        "Next 7 days: improve airflow, keep foliage dry, and use a crop-labeled fungicide if disease pressure remains active.",
        "Monitor: check whether lesions are coalescing and reducing photosynthetic area on new leaves.",
    ]),
    "leaf_scorch": "\n".join([
        "Immediate: remove badly scorched leaves only if they are no longer supporting the plant and correct visible water stress.",
        "Next 7 days: stabilize irrigation and review salinity, heat exposure, and root-zone stress.",
        "Monitor: follow leaf edge necrosis on new growth to distinguish stress from infectious spread.",
    ]),
    "leaf_mold": "\n".join([
        "Immediate: remove infected tomato leaves and lower humidity around the crop canopy.",
        "Next 7 days: improve greenhouse or field airflow and apply a tomato-labeled fungicide if humidity remains high.",
        "Monitor: watch the undersides of leaves for olive-brown mold and new chlorotic patches.",
    ]),
    "septoria_leaf_spot": "\n".join([
        "Immediate: prune infected lower tomato leaves and discard debris away from the crop.",
        "Next 7 days: keep irrigation off foliage, mulch bare soil, and maintain a preventive fungicide interval if needed.",
        "Monitor: check for small circular lesions with dark borders moving upward through the canopy.",
    ]),
    "target_spot": "\n".join([
        "Immediate: remove the most affected leaves and reduce canopy wetness.",
        "Next 7 days: strengthen airflow and use a labeled fungicide program suited to tomato target spot pressure.",
        "Monitor: watch for enlarging target-like lesions on leaves and fruit shoulders.",
    ]),
    "bacterial_spot": "\n".join([
        "Immediate: remove the worst infected tissue and avoid handling plants while foliage is wet.",
        "Next 7 days: reduce splash, sanitize tools, and apply copper-based bactericide only where local label guidance supports it.",
        "Monitor: inspect new leaves and fruit for greasy dark lesions and secondary spread after storms.",
    ]),
    "mosaic_virus": "\n".join([
        "Immediate: rogue severely affected plants because viral infections do not recover and can spread mechanically.",
        "Next 7 days: sanitize hands, stakes, and tools frequently and control insect vectors where relevant.",
        "Monitor: watch nearby plants for mottling, distortion, and stunting on new growth.",
    ]),
    "yellow_leaf_curl_virus": "\n".join([
        "Immediate: remove the most affected tomato plants if infection is widespread and suppress whitefly pressure immediately.",
        "Next 7 days: deploy vector control, reflective mulch where practical, and protect healthy plants from reinfestation.",
        "Monitor: check upper leaves for curling, chlorosis, and reduced vigor across adjacent rows.",
    ]),
    "spider_mites": "\n".join([
        "Immediate: isolate hot spots and wash leaf undersides if infestation is still light.",
        "Next 7 days: raise humidity where crop-safe, reduce dust stress, and use a labeled miticide or biological control strategy.",
        "Monitor: inspect underside webbing and stippling every 2 to 3 days until pressure drops.",
    ]),
    "haunglongbing": "\n".join([
        "Immediate: flag the citrus tree for expert follow-up because HLB is systemic and high-risk.",
        "Next 7 days: remove confirmed trees according to local agricultural authority guidance and intensify psyllid control.",
        "Monitor: inspect neighboring citrus for blotchy mottle, lopsided fruit, and canopy thinning.",
    ]),
    "common_rust": "\n".join([
        "Immediate: keep the crop under observation; many corn rust infections are manageable when pressure is low.",
        "Next 7 days: protect upper canopy leaves with a labeled fungicide only if disease is moving upward and growth stage justifies treatment.",
        "Monitor: follow pustule density on the ear leaf and leaves above it.",
    ]),
    "northern_leaf_blight": "\n".join([
        "Immediate: note affected fields and prioritize scouting in humid blocks with dense canopies.",
        "Next 7 days: apply a labeled corn fungicide if lesions are advancing toward the upper canopy before grain fill.",
        "Monitor: watch for long cigar-shaped lesions and rapid spread after dew-heavy mornings.",
    ]),
    "cercospora_leaf_spot": "\n".join([
        "Immediate: remove or mark heavily affected leaves and reduce prolonged leaf wetness where possible.",
        "Next 7 days: strengthen airflow and apply a crop-labeled fungicide if new lesions continue to appear.",
        "Monitor: track lesion density and any gray-center spotting on recent growth.",
    ]),
    "esca": "\n".join([
        "Immediate: mark symptomatic vines and avoid spreading infected pruning debris within the block.",
        "Next 7 days: prune during dry conditions, disinfect tools, and review trunk disease management practices.",
        "Monitor: watch for tiger-striping, cane dieback, and recurring vine decline.",
    ]),
}


DEFAULT_RECOMMENDATION_AR = "\n".join([
    "إجراءات فورية: اعزل النبات أو الصف المصاب، وأزل الأوراق التالفة بشدة، وعقم الأدوات بعد الاستخدام.",
    "الأيام السبعة القادمة: قلل من بلل الأوراق، وحسّن تدفق الهواء، واستخدم علاجًا معتمدًا للمحصول بناءً على الإرشاد الزراعي المحلي.",
    "راقب: أعد فحص النموات الجديدة كل 48 إلى 72 ساعة وتدخل إذا استمرت البقع في الاتساع."
])


TREATMENT_MAP_AR: dict[str, str] = {
    "healthy": "\n".join([
        "إجراءات فورية: لا توجد إشارة مرضية مهيمنة؛ حافظ على استمرار الإنتاج وتجنب المعالجة الكيميائية غير الضرورية.",
        "الأيام السبعة القادمة: حافظ على ري منتظم، وتهوية جيدة، وتغذية متوازنة لتجنب تفشي الأمراض المرتبطة بالإجهاد.",
        "راقب: افحص الأوراق الجديدة أسبوعيًا للتأكد من عدم وجود بقع أو اصفرار أو بياض أو تغذية حشرية."
    ]),
    "apple_scab": "\n".join([
        "إجراءات فورية: أزل الأوراق المتساقطة والأوراق المصابة بشدة لأن جرب التفاح يقضي الشتاء في بقايا النباتات.",
        "الأيام السبعة القادمة: قلم الفروع الداخلية الكثيفة لتحسين تدفق الهواء واستخدم مبيدًا فطريًا واقيًا معتمدًا قبل أو خلال فترات الرطوبة.",
        "راقب: افحص الأوراق الجديدة والثمار بحثًا عن بقع جديدة بلون زيتوني بني بعد هطول الأمطار."
    ]),
    "cedar_apple_rust": "\n".join([
        "إجراءات فورية: أزل الأوراق المصابة بشدة قدر الإمكان وقلل من وجود العوائل البديلة القريبة مثل أورام العرعر.",
        "الأيام السبعة القادمة: احمِ النموات الجديدة للتفاح باستخدام مبيد فطري معتمد للصدأ أثناء الطقس الرطب النشط.",
        "راقب: ابحث عن بقع برتقالية زاهية وتجدد لنشاط الأبواغ بعد المطر."
    ]),
    "black_rot": "\n".join([
        "إجراءات فورية: قلم النموات المصابة والثمار والأوراق المصابة أسفل الأعراض الظاهرة وعقم الأدوات بين كل عملية قص.",
        "الأيام السبعة القادمة: حسّن تهوية غطاء النبات وحافظ على برنامج وقائي للمبيدات الفطرية إذا ظل الطقس رطبًا.",
        "راقب: افحص العناقيد والأوراق مرتين أسبوعيًا بحثًا عن بقع داكنة متسعة أو ثمار محنطة."
    ]),
    "powdery_mildew": "\n".join([
        "إجراءات فورية: أزل الأوراق الأكثر إصابة وقلل من المناطق المظللة والراكدة الهواء في النبات.",
        "الأيام السبعة القادمة: تجنب التسميد النيتروجيني الزائد والري العلوي، واستخدم الكبريت أو بيكربونات البوتاسيوم حيثما كان ذلك معتمدًا.",
        "راقب: افحص النموات الجديدة بحثًا عن مسحوق أبيض لأن الأنسجة الغضة هي الأكثر عرضة للإصابة."
    ]),
    "early_blight": "\n".join([
        "إجراءات فورية: أزل الأوراق السفلية المصابة للحد من تطاير الأبواغ من التربة إلى الأوراق السليمة.",
        "الأيام السبعة القادمة: ضع نشارة (ملش) على التربة المكشوفة، واسقِ عند القاعدة، وابدأ برنامج مبيدات فطريات وقائية معتمدة.",
        "راقب: تتبع البقع ذات الحلقات المتحدة المركز على الأوراق القديمة وأي حركة صعودية للمرض في النبات."
    ]),
    "late_blight": "\n".join([
        "إجراءات فورية: اعزل النباتات المصابة بسرعة وأزل الأنسجة المصابة بشدة لأن اللفحة المتأخرة تنتشر بسرعة في الأجواء الباردة الرطبة.",
        "الأيام السبعة القادمة: تجنب الري العلوي وطبق مبيدًا فطريًا مخصصًا للفحة المتأخرة فورًا وفقًا للإرشاد المحلي.",
        "راقب: افحص النباتات المجاورة يوميًا بحثًا عن بقع مائية، وإصابات الساق، وانهيار سريع لغطاء النبات."
    ]),
    "leaf_blight": "\n".join([
        "إجراءات فورية: أزل الأوراق المصابة بشدة ونظف البقايا المصابة من منطقة الزراعة.",
        "الأيام السبعة القادمة: حسّن تدفق الهواء، وحافظ على جفاف الأوراق، واستخدم مبيدًا فطريًا معتمدًا إذا ظل ضغط المرض نشطًا.",
        "راقب: افحص ما إذا كانت البقع تلتحم وتقلل من مساحة التمثيل الضوئي على الأوراق الجديدة."
    ]),
    "leaf_scorch": "\n".join([
        "إجراءات فورية: أزل الأوراق المحترقة بشدة فقط إذا لم تعد تدعم النبات، وعالج إجهاد نقص المياه الواضح.",
        "الأيام السبعة القادمة: اضبط عملية الري وراجع ملوحة التربة، والتعرض للحرارة، وإجهاد منطقة الجذور.",
        "راقب: تتبع موت أطراف وحواف الأوراق في النموات الجديدة للتمييز بين الإجهاد البيئي والانتشار المرضي."
    ]),
    "leaf_mold": "\n".join([
        "إجراءات فورية: أزل أوراق الطماطم المصابة وخفض مستويات الرطوبة حول غطاء النبات.",
        "الأيام السبعة القادمة: حسّن تدفق الهواء في الدفيئة أو الحقل، وطبق مبيدًا فطريًا معتمدًا للطماطم إذا ظلت الرطوبة مرتفعة.",
        "راقب: افحص السطح السفلي للأوراق بحثًا عن عفن زيتوني بني وبقع صفراء جديدة."
    ]),
    "septoria_leaf_spot": "\n".join([
        "إجراءات فورية: قلم الأوراق السفلية المصابة للطماطم وتخلص من البقايا بعيدًا عن منطقة الزراعة.",
        "الأيام السبعة القادمة: حافظ على بقاء أوراق الشجر جافة أثناء الري، وضع نشارة على التربة، وحافظ على برنامج وقائي للمبيدات الفطرية عند الحاجة.",
        "راقب: افحص النبات بحثًا عن بقع دائرية صغيرة ذات حواف داكنة تنتقل لأعلى غطاء النبات."
    ]),
    "target_spot": "\n".join([
        "إجراءات فورية: أزل الأوراق الأكثر تضررًا لتقليل انتشار العدوى وخفض رطوبة غطاء النبات.",
        "الأيام السبعة القادمة: حسّن التهوية واستخدم برنامج مبيدات فطريات مناسب لمرض البقعة المستهدفة في الطماطم.",
        "راقب: راقب اتساع البقع الدائرية التي تشبه الهدف على الأوراق وأكتاف الثمار."
    ]),
    "bacterial_spot": "\n".join([
        "إجراءات فورية: أزل الأنسجة الأشد إصابة وتجنب التعامل مع النباتات أو لمسها وهي مبللة بالماء.",
        "الأيام السبعة القادمة: قلل من تناثر المياه، وعقم الأدوات، وطبق مركبات النحاس البكتيرية فقط وفقًا للتوجيهات المحلية للملصق.",
        "راقب: افحص الأوراق والثمار الجديدة بحثًا عن بقع داكنة دهنية والانتشار الثانوي للمرض بعد العواصف."
    ]),
    "mosaic_virus": "\n".join([
        "إجراءات فورية: تخلص من النباتات المصابة بشدة لأن الإصابات الفيروسية لا تشفى ويمكن أن تنتشر ميكانيكيًا.",
        "الأيام السبعة القادمة: عقّم يديك والأدوات والدعامات باستمرار، وكافح الحشرات الناقلة للمرض حيثما أمكن.",
        "راقب: راقب النباتات المجاورة بحثًا عن تبرقش الأوراق، وتشوهها، وتقزم النموات الجديدة."
    ]),
    "yellow_leaf_curl_virus": "\n".join([
        "إجراءات فورية: أزل نباتات الطماطم المصابة بشدة إذا كان المرض منتشرًا وكافح الذبابة البيضاء فورًا.",
        "الأيام السبعة القادمة: استخدم وسائل مكافحة الناقل (الذبابة البيضاء)، والملش العاكس، واحم النباتات السليمة من إعادة الإصابة.",
        "راقب: افحص الأوراق العلوية للتأكد من عدم وجود تجعد للأعلى، وااصفرار، وضعف في القوة عبر الصفوف المجاورة."
    ]),
    "spider_mites": "\n".join([
        "إجراءات فورية: اعزل البؤر المصابة واغسل السطح السفلي للأوراق بالماء إذا كانت الإصابة خفيفة.",
        "الأيام السبعة القادمة: ارفع الرطوبة حيثما كان ذلك آمنًا للمحصول، وقلل من إجهاد الغبار، واستخدم مبيدًا أكاروسيًا أو مكافحة بيولوجية.",
        "راقب: افحص نسيج العنكبوت والتنقيط الأصفر على السطح السفلي للأوراق كل يومين إلى 3 أيام حتى يزول خطر الإصابة."
    ]),
    "haunglongbing": "\n".join([
        "إجراءات فورية: ضع علامة على شجرة الحمضيات المصابة للاستعانة بخبير للمتابعة لأن مرض اخضرار الحمضيات جهازي وعالي الخطورة.",
        "الأيام السبعة القادمة: أزل الأشجار المؤكدة وفقًا لتوجيهات السلطة الزراعية المحلية وكثف مكافحة حشرة بسيلا الحمضيات.",
        "راقب: افحص أشجار الحمضيات المجاورة بحثًا عن تبرقش الأوراق، وثمار غير متناظرة، وتراجع في كثافة الأوراق."
    ]),
    "common_rust": "\n".join([
        "إجراءات فورية: ابقِ المحصول تحت المراقبة؛ فإصابات صدأ الذرة يمكن السيطرة عليها عندما يكون ضغط المرض منخفضًا.",
        "الأيام السبعة القادمة: احمِ أوراق غطاء النبات العلوي بمبيد فطري معتمد فقط إذا كان المرض يتحرك لأعلى وكان عمر النبات يبرر ذلك.",
        "راقب: تتبع كثافة البثرات الصدئية على ورقة الكوز والأوراق التي تعلوها."
    ]),
    "northern_leaf_blight": "\n".join([
        "إجراءات فورية: سجل الحقول المتأثرة وأعطِ الأولوية للفحص في القطاعات الرطبة ذات الكثافة النباتية العالية.",
        "الأيام السبعة القادمة: طبق مبيدًا فطريًا معتمدًا للذرة إذا كانت البقع تتقدم نحو الأوراق العلوية قبل اكتمال امتلاء الحبوب.",
        "راقب: راقب البقع الطولية التي تشبه السيجار والانتشار السريع بعد الصباح الباكر المليء بالندى."
    ]),
    "cercospora_leaf_spot": "\n".join([
        "إجراءات فورية: أزل أو ضع علامة على الأوراق المصابة بشدة وقلل من بلل الأوراق لفترات طويلة حيثما أمكن.",
        "الأيام السبعة القادمة: حسّن تدفق الهواء وطبق مبيدًا فطريًا معتمدًا للمحصول إذا استمر ظهور بقع جديدة.",
        "راقب: تتبع كثافة البقع وأي بقع ذات مركز رمادي على النموات الحديثة."
    ]),
    "esca": "\n".join([
        "إجراءات فورية: ضع علامة على الكرمات التي تظهر عليها الأعراض وتجنب نشر مخلفات التقليم المصابة داخل الحقل.",
        "الأيام السبعة القادمة: قلم الفروع في ظروف جافة، وعقم الأدوات، وراجع ممارسات إدارة أمراض الجذع.",
        "راقب: راقب تبرقش الأوراق (تخطيط النمر)، وموت الأغصان، والتراجع المتكرر للكرمة."
    ]),
}


def recommendation_for_label(label: str, lang: str = "en") -> str:
    normalized = (
        label.lower()
        .replace("___", "_")
        .replace("-", "_")
        .replace(" ", "_")
        .replace("(", "")
        .replace(")", "")
    )

    t_map = TREATMENT_MAP_AR if lang == "ar" else TREATMENT_MAP
    default_rec = DEFAULT_RECOMMENDATION_AR if lang == "ar" else DEFAULT_RECOMMENDATION

    if "healthy" in normalized:
        return t_map["healthy"]

    matches = []
    for canonical_key, aliases in LABEL_ALIASES.items():
        if canonical_key == "healthy":
            continue
        for alias in aliases:
            if alias in normalized:
                matches.append((canonical_key, len(alias)))

    if matches:
        matches.sort(key=lambda x: x[1], reverse=True)
        return t_map[matches[0][0]]

    return default_rec
