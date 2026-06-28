from app.services.recommendations import recommendation_for_label


def test_recommendation_matches_tomato_alias_variants():
    recommendation = recommendation_for_label("Tomato___Septorialeafspot")
    assert "small circular lesions" in recommendation


def test_recommendation_matches_spider_mite_variant():
    recommendation = recommendation_for_label("Tomato___Spider_mites Two-spotted_spider_mite")
    assert "underside webbing" in recommendation


def test_recommendation_matches_yellow_leaf_curl_variant():
    recommendation = recommendation_for_label("Tomato___TomatoYellowLeafCurlVirus")
    assert "whitefly" in recommendation


def test_recommendation_matches_tomato_alias_variants_ar():
    recommendation = recommendation_for_label("Tomato___Septorialeafspot", lang="ar")
    assert "بقع دائرية صغيرة ذات حواف داكنة" in recommendation


def test_recommendation_matches_spider_mite_variant_ar():
    recommendation = recommendation_for_label("Tomato___Spider_mites Two-spotted_spider_mite", lang="ar")
    assert "نسيج العنكبوت والتنقيط الأصفر" in recommendation


def test_recommendation_matches_yellow_leaf_curl_variant_ar():
    recommendation = recommendation_for_label("Tomato___TomatoYellowLeafCurlVirus", lang="ar")
    assert "الذبابة البيضاء" in recommendation
