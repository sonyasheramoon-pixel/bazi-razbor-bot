from bazi_knowledge import STEM_INFO, DM_PROFILE

def cat_report(bazi):
    stem = bazi.day_master
    elem, yin_yang = STEM_INFO.get(stem, ("?", "?"))

    return {
        "dm": stem,
        "elem": elem,
        "profile": DM_PROFILE.get(stem, "Характер уточняется."),
        "money": "Деньги приходят через правильную роль, а не рывок.",
        "work": "Работа должна совпадать с ритмом, иначе выгорание.",
        "relation": "Важны границы и договор, не молчание.",
        "health": "Режим сна — ключ к восстановлению.",
    }
