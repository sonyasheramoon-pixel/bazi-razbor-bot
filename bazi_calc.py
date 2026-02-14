from dataclasses import dataclass
from typing import Optional
from lunar_python import Solar

@dataclass
class BaziResult:
    year: str
    month: str
    day: str
    hour: Optional[str]
    day_master: str

def calc_bazi(y: int, m: int, d: int, hour: Optional[int]) -> BaziResult:
    solar = Solar.fromYmdHms(y, m, d, hour if hour is not None else 12, 0, 0)
    lunar = solar.getLunar()
    ec = lunar.getEightChar()

    return BaziResult(
        year=ec.getYear(),
        month=ec.getMonth(),
        day=ec.getDay(),
        hour=ec.getTime() if hour is not None else None,
        day_master=ec.getDay()[0],
    )

def year_pillar(y: int) -> str:
    solar = Solar.fromYmdHms(y, 6, 21, 12, 0, 0)
    return solar.getLunar().getEightChar().getYear()
