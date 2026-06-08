from fastapi import APIRouter, Query

router = APIRouter(tags=["Moscow Detail"])

# Демо-данные для Москвы
MOCK_DISTRICTS = {
    "Котловка": {"dtp": 125, "dead": 15, "injured": 145},
    "Марьино": {"dtp": 98, "dead": 12, "injured": 115},
    "Солнцево": {"dtp": 87, "dead": 9, "injured": 102},
    "Бескудниковский": {"dtp": 76, "dead": 8, "injured": 89},
    "Рязанский": {"dtp": 92, "dead": 11, "injured": 108},
    "Теплый Стан": {"dtp": 68, "dead": 7, "injured": 79},
    "Ясенево": {"dtp": 71, "dead": 8, "injured": 83},
    "Митино": {"dtp": 82, "dead": 9, "injured": 95},
    "Бутово": {"dtp": 79, "dead": 8, "injured": 92},
    "Хамовники": {"dtp": 94, "dead": 10, "injured": 109}
}


@router.get("/moscow/districts")
def get_moscow_districts(category: str = Query("all")):
    """Статистика по районам Москвы"""
    districts = MOCK_DISTRICTS.copy()

    if category != "all":
        factor = 0.3 if category == "children" else 0.4
        for d in districts:
            districts[d]["dtp"] = int(districts[d]["dtp"] * factor)
            districts[d]["dead"] = int(districts[d]["dead"] * factor)
            districts[d]["injured"] = int(districts[d]["injured"] * factor)

    total = {
        "dtp": sum(d["dtp"] for d in districts.values()),
        "dead": sum(d["dead"] for d in districts.values()),
        "injured": sum(d["injured"] for d in districts.values())
    }

    return {"districts": districts, "total": total, "category": category}


@router.get("/moscow/points")
def get_moscow_points(region: str = Query("all"), category: str = Query("all")):
    """Возвращает пустой GeoJSON"""
    return {
        "type": "FeatureCollection",
        "features": []
    }