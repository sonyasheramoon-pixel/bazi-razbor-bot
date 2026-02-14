from texts_cat import CAT_SOUND
from bazi_reading import cat_report

def format_full(bazi):
    r = cat_report(bazi)
    return (
        f"{CAT_SOUND}.\n"
        f"Твой День личности: **{r['dm']} ({r['elem']})**\n\n"
        f"{r['profile']}\n\n"
        f"Работа: {r['work']}\n"
        f"Деньги: {r['money']}\n"
        f"Отношения: {r['relation']}\n"
        f"Здоровье: {r['health']}\n\n"
        "Хочешь разобрать глубже? Напиши: работа / деньги / отношения / кризис"
    )
