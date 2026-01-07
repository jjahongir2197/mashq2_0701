def yosh_hisoblash(tug_yil, joriy_yil = 2024):
    return joriy_yil - tug_yil

def kabisa_yili(yil):
    return (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0)

def oy_nomi(oy_raqam):
    oylar = ["yanvar", "fevral", "mart", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentabr", "oktabr", "noyabr", "dekabr"]
    return oylar[oy_raqam - 1]


from sana import yosh_hisoblash, kabisa_yili, oy_nomi

print("yosh", yosh_hisoblash(2000))
print("2024 kabisa yilmi.", kabisa_yili(2024))
print("3-oy", oy_nomi(3))
