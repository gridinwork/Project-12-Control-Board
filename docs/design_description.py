# -*- coding: utf-8 -*-
"""OmelettePro (174) - плата контроллера гриля за дисплеем. Описание: каждый вывод -> цепь.
Вывод '#n' - номер вывода по даташиту. Координаты платы (мм): вид со стороны деталей (изнутри корпуса), 0 - левый нижний угол."""
G, V5, V33, VB = "GND", "+5V", "+3V3", "VBAT"
PARTS = []


def add(ref, lcsc, value, group, pins, pcb=(0, 0, 0, 1)):
    PARTS.append(dict(ref=ref, lcsc=lcsc, value=value, group=group, pins={"#" + str(k): v for k, v in pins.items()}, pcb=pcb))


R_ = {"0R": "C21189", "33R": "C23140", "330R": "C144668", "1k": "C21190", "4.7k": "C23162", "8.2k": "C25981", "10k": "C25804", "24.9k": "C227732", "47k": "C25819", "56k": "C23206", "150k": "C22807", "180k": "C22827", "100k": "C25803", "1M": "C22935", "100R": "C22775", "4.7k_0805": "C17673", "20R_1206": "C17955", "10R_1206": "C17903"}
C_ = {"100nF": "C14663", "1uF": "C15849", "4.7uF": "C19666", "10uF_0805": "C15850", "22uF_1206": "C87996", "10uF_50V": "C380537", "10pF": "C1634", "10nF": "C57112", "1nF": "C1588", "220nF": "C21120", "22nF": "C77571", "47uF_50V": "C72523", "220uF_10V": "C72494", "100nF_0805": "C49678"}
_n = {"R": 0, "C": 0}


def skip(kind, k=1): _n[kind] += k                                     # v5: деталь убрана, номера остальных не сдвигаются


def R(val, a, b, group):
    _n["R"] += 1; add("R%d" % _n["R"], R_[val], val.split("_")[0], group, {1: a, 2: b}); return "R%d" % _n["R"]


def C(val, a, b, group):
    _n["C"] += 1; add("C%d" % _n["C"], C_[val], val.split("_")[0], group, {1: a, 2: b}); return "C%d" % _n["C"]


# ---------- 1. Вход батареи ----------
g = "1_input"
add("J1", "C45384757", "BAT_PLUS_M4", g, {1: "VBAT_IN", 2: "VBAT_IN", 3: "VBAT_IN", 4: "VBAT_IN"})
add("J2", "C45384757", "BAT_MINUS_M4", g, {1: G, 2: G, 3: G, 4: G})
add("F1", "C2762485", "30A", g, {1: "VBAT_IN", 2: VB})
add("D1", "C84732", "SMBJ28A", g, {1: VB, 2: G})
C("10uF_50V", VB, G, g); C("100nF_0805", VB, G, g); C("47uF_50V", VB, G, g)
R("100k", VB, "VBAT_S", g); R("10k", "VBAT_S", G, g); C("100nF", "VBAT_S", G, g)

# ---------- 2. Нагрев: 3 ключа зон + общий ключ + шунт ----------
g = "2_heaters"
for z in (1, 2, 3):                                                   # v5: три одинаковых винтовых клеммника (Олег, 16.12.2026)
    add("J%d" % (2 + z), "C474952", "HEATER%d" % z, g, {1: VB, 2: "HTR%d" % z})
    add("Q%d" % z, "C194661", "NTMFS5C430NL", g, {1: "HCOM", 2: "HCOM", 3: "HCOM", 4: "GATE%d" % z, 5: "HTR%d" % z})
    R("330R", "GDRV%d" % z, "GATE%d" % z, g); R("10k", "GATE%d" % z, G, g)
for q in (4, 5):
    add("Q%d" % q, "C194661", "NTMFS5C430NL", g, {1: "SHUNT_P", 2: "SHUNT_P", 3: "SHUNT_P", 4: "GATE_MAIN", 5: "HCOM"})
R("330R", "GDRV_MAIN", "GATE_MAIN", g); R("10k", "GATE_MAIN", G, g)
add("RS1", "C2903470", "1mR", g, {1: "SHUNT_P", 2: G})
R("10k", "HCOM", G, g); R("100k", "HCOM", "HCOM_S", g); R("10k", "HCOM_S", G, g); C("100nF", "HCOM_S", G, g)

# ---------- 3. Драйверы затворов и измерение тока ----------
g = "3_drivers"
add("U1", "C155176", "SN74AHCT125DR", g, {1: G, 2: "EN1", 3: "GDRV1", 4: G, 5: "EN2", 6: "GDRV2", 7: G, 8: "GDRV3", 9: "EN3", 10: G, 11: "STRIP_5V", 12: "STRIP_D", 13: G, 14: V5})
add("U2", "C842287", "74AHCT1G125", g, {1: G, 2: "EN_MAIN", 3: G, 4: "GDRV_MAIN", 5: V5})
C("100nF", V5, G, g); C("100nF", V5, G, g)
for n in ("PWM1", "PWM2", "PWM3", "MAIN_EN"): R("10k", n, G, g)
R("10k", "SAFE_OK", "SAFE_M", g); R("10k", "SAFE_RAW", V33, g)     # МК читает защёлку через 10 кОм; Q6 больше нет (v2)
add("U3", "C122882", "INA180A3", g, {1: "ISENSE", 2: G, 3: "SHUNT_PS", 4: "SHUNT_N", 5: V33}); C("100nF", V33, G, g)
R("0R", "SHUNT_N", G, g)
R("1k", "ISENSE", "ISENSE_F", g); C("22nF", "ISENSE_F", G, g)

# ---------- 4. Аппаратная защита: перегрев 3 зон и ток ----------
g = "4_protection"
add("U4", "C7932", "LM2901DR", g, {1: "SAFE_RAW", 2: "SAFE_RAW", 3: V5, 4: "VREF_T", 5: "NTC1P_F", 6: "VREF_T", 7: "NTC2P_F", 8: "VREF_T", 9: "NTC3P_F", 10: "ISENSE_F", 11: "VREF_I", 12: G, 13: "SAFE_RAW", 14: "SAFE_RAW"})
C("100nF", V5, G, g)
R("180k", V33, "VREF_T", g); R("10k", "VREF_T", G, g); C("100nF", "VREF_T", G, g)
R("10k", V33, "VREF_I", g); R("56k", "VREF_I", G, g); C("100nF", "VREF_I", G, g)
# v5: один термистор на нагреватель (решение Олега 16.12.2026), впаивается двумя проводами. Он работает и на защиту, и на МК:
# NTCzP -> 10 кОм -> компаратор и отдельно NTCzP -> 100 кОм -> АЦП, поэтому сбой вывода МК защиту не отключает
for z in (1, 2, 3):
    add("RT%d" % z, "C2894925", "NTC100k_ZONE%d" % z, g, {1: "NTC%dP" % z, 2: G})
    skip("R", 2); skip("C")
    R("10k", V33, "NTC%dP" % z, g); R("10k", "NTC%dP" % z, "NTC%dP_F" % z, g); C("100nF", "NTC%dP_F" % z, G, g); R("100k", "NTC%dP" % z, "NTC%dP_A" % z, g)

# ---------- 5. Питание 5 В и 3,3 В ----------
g = "5_power"
add("F2", "C182445", "3A", g, {1: VB, 2: "VIN_5V"})
add("U5", "C841384", "LMR33630ADDAR", g, {1: G, 2: "VIN_5V", 3: "EN_5V", 5: "FB_5V", 6: "VCC_BUCK", 7: "BOOT", 8: "SW", 9: G})
C("10uF_50V", "VIN_5V", G, g); C("100nF_0805", "VIN_5V", G, g); C("100nF_0805", "BOOT", "SW", g); C("1uF", "VCC_BUCK", G, g)
R("100k", "VIN_5V", "EN_5V", g); R("8.2k", "EN_5V", G, g)          # старт около 16 В: не мешать предзаряду батареи
add("L1", "C128692", "10uH", g, {1: "SW", 2: V5})
R("100k", V5, "FB_5V", g); R("24.9k", "FB_5V", G, g)
for _ in range(4): C("22uF_1206", V5, G, g)
add("U6", "C404027", "TLV75533PDBVR", g, {1: V5, 2: G, 3: V5, 5: V33}); C("1uF", V5, G, g); C("10uF_0805", V33, G, g)
add("LED1", "C2286", "PWR", g, {1: "LED1_A", 2: G}); R("1k", V33, "LED1_A", g)

# ---------- 6. Микроконтроллер ----------
g = "6_mcu"
mcu = {1: V33, 2: "LED_ST", 5: "OSC_IN", 6: "OSC_OUT", 7: "NRST", 9: "NTC1P_A", 11: "NTC2P_A", 12: G, 13: "VDDA",
       15: "NTC3P_A", 16: "BAT_DATA_M", 17: "ISENSE_A", 18: G, 19: V33, 20: "VBAT_S", 21: "HCOM_S", 22: "BAT_ID_M", 23: "T_PWR", 24: "T_DISP", 28: "BOOT1",
       29: "FAN_PWM", 30: "VCAP", 31: G, 32: V33, 33: "ARM", 34: "SAFE_M", 36: "TRIP_N", 37: "PWM1", 38: "PWM2", 39: "PWM3", 40: "MAIN_EN", 41: "STRIP_D",
       42: "DBG_TX", 43: "DBG_RX", 46: "SWDIO", 47: G, 48: V33, 49: "SWCLK", 50: "TP_RST_M", 51: "LCD_CS", 52: "LCD_DC", 53: "LCD_RST", 54: "TP_INT_M",
       55: "SPI_SCK", 56: "LCD_TE", 57: "SPI_MOSI", 58: "I2C_SCL", 59: "I2C_SDA", 60: "BOOT0", 61: "BL_PWM", 62: "BUZ_PWM", 63: G, 64: V33}
add("U7", "C74524", "STM32F401RCT6", g, mcu)
for _ in range(5): C("100nF", V33, G, g)
C("4.7uF", V33, G, g); C("4.7uF", "VCAP", G, g)
add("FB1", "C14709", "120R", g, {1: V33, 2: "VDDA"}); C("1uF", "VDDA", G, g); C("100nF", "VDDA", G, g)
add("Y1", "C13738", "16MHz", g, {1: "OSC_IN", 2: G, 3: "OSC_OUT", 4: G}); C("10pF", "OSC_IN", G, g); C("10pF", "OSC_OUT", G, g)
R("10k", "BOOT0", G, g); R("10k", V33, "NRST", g); C("100nF", "NRST", G, g)
add("LED2", "C2286", "STATUS", g, {1: "LED2_A", 2: "LED_ST"}); R("1k", V33, "LED2_A", g)
# v5: один боковой SMD-разъём у нижнего края вместо двух штыревых: под дисплеем выводов в отверстия быть не должно
add("J9", "C42376901", "PROG_SWD_UART", g, {1: V33, 2: G, 3: "SWDIO", 4: "SWCLK", 5: "NRST", 6: "BOOT0", 7: "DBG_TX", 8: "DBG_RX", 9: G, 10: G})
for n, net in (("TH1", "T_PWR"), ("TH2", "T_DISP")):
    add(n, "C13564", "NTC10k", g, {1: net, 2: G}); R("10k", V33, net, g); C("100nF", net, G, g)

# ---------- 7. Дисплей и тач ----------
g = "7_display"
# Гнездо C42420567 нумеруется змейкой (нечётные - нижний ряд, чётные - верхний), дисплей - по кругу. После двух сгибов шлейфа, вид на гнездо:
# контакты дисплея 1..12 - верхний ряд слева направо, 13..24 - нижний справа налево. Поэтому d -> 2d (1..12) и d -> 49-2d (13..24).
DISP = {1: V33, 2: "TP_SCL", 3: "TP_SDA", 4: "TP_INT", 5: "TP_RST", 6: G, 7: V33, 8: "LED_A", 9: "LED_K", 10: V33, 11: G, 12: "LCD_RST", 13: G, 14: "LCD_SDA",
        15: G, 16: "LCD_SCK", 17: G, 21: "LCD_CS", 23: "LCD_DC", 24: "LCD_TE"}
add("J11", "C42420567", "DISPLAY_24P", g, {**{(2 * d if d <= 12 else 49 - 2 * d): n for d, n in DISP.items()}, 25: G, 26: G, 27: G, 28: G})
R("33R", "SPI_SCK", "LCD_SCK", g); R("33R", "SPI_MOSI", "LCD_SDA", g); C("100nF", V33, G, g); C("10uF_0805", V33, G, g); R("10k", V33, "LCD_CS", g)
add("U8", "C27416", "RT9193-18GB", g, {1: V33, 2: G, 3: V33, 4: "LDO_BP", 5: "V1V8"}); C("22nF", "LDO_BP", G, g); C("1uF", V33, G, g); C("1uF", "V1V8", G, g)
R("0R", "V1V8", "VTP", g); RNF = R("0R", V33, "VTP", g)                      # второй резистор НЕ ставить: выбор уровней тача 1,8 / 3,3 В
add("U9", "C53434", "TXS0102", g, {1: "I2C_SCL", 2: G, 3: "VTP", 4: "TP_SCL", 5: "TP_SDA", 6: "VTP", 7: V33, 8: "I2C_SDA"})
add("U10", "C53434", "TXS0102", g, {1: "TP_RST_M", 2: G, 3: "VTP", 4: "TP_RST", 5: "TP_INT", 6: "VTP", 7: V33, 8: "TP_INT_M"})
for n in ("VTP", V33, "VTP", V33): C("100nF", n, G, g)
R("20R_1206", V5, "LED_A", g); add("Q7", "C20917", "AO3400A", g, {1: "BL_G", 2: G, 3: "BL_D"}); R("10R_1206", "LED_K", "BL_D", g); R("330R", "BL_PWM", "BL_G", g); R("10k", "BL_G", G, g)

# ---------- 8. Лента, бипер, вентилятор, крышка, батарея ----------
g = "8_outputs"
add("J12", "C144394", "LED_STRIP", g, {1: V5, 2: "STRIP_OUT", 3: G}); R("330R", "STRIP_5V", "STRIP_OUT", g); C("220uF_10V", V5, G, g)
add("BZ1", "C94599", "MLT-8530", g, {1: "BUZ_P", 2: "BUZ_N", 4: "BUZ_N"}); R("10R_1206", V5, "BUZ_P", g)
add("Q8", "C20917", "AO3400A", g, {1: "BUZ_G", 2: G, 3: "BUZ_N"}); add("D2", "C81598", "1N4148W", g, {1: "BUZ_P", 2: "BUZ_N"}); R("330R", "BUZ_PWM", "BUZ_G", g); R("10k", "BUZ_G", G, g)
add("J14", "C158012", "FAN_5V", g, {1: V5, 2: "FAN_N"}); add("Q9", "C20917", "AO3400A", g, {1: "FAN_G", 2: G, 3: "FAN_N"}); add("D3", "C8598", "B5819W", g, {1: V5, 2: "FAN_N"}); R("330R", "FAN_PWM", "FAN_G", g); R("10k", "FAN_G", G, g)
skip("R", 2); skip("C")                                                # v5: датчика крышки нет (J15 и обвязка убраны)
add("J16", "C144395", "BAT_SIGNALS", g, {1: "BAT_DET", 2: "BAT_DATA", 3: "BAT_ID", 4: G})
R("10k", "BAT_DET", G, g)
R("4.7k_0805", "BAT_DATA", "BAT_DATA_M", g); R("47k", V33, "BAT_DATA_M", g); add("D4", "C47546", "BAT54S", g, {1: G, 2: V33, 3: "BAT_DATA_M"})
R("4.7k_0805", "BAT_ID", "BAT_ID_M", g); R("10k", V33, "BAT_ID_M", g); C("100nF", "BAT_ID_M", G, g); add("D5", "C47546", "BAT54S", g, {1: G, 2: V33, 3: "BAT_ID_M"})

R("0R", "SHUNT_PS", "SHUNT_P", "3_drivers")                             # отдельный провод измерения от шунта, как и R20 на минусе

# ---------- v2, по отчёту тестировщика 15.12.2026: защита не зависит от МК, защёлка, элементы "И" ----------
g = "4_protection"
# Защёлка: любое срабатывание U4 (SAFE_RAW = 0) сбрасывает Q; обратно только фронтом ARM от МК и только если авария ушла
add("U11", "C458768", "74LVC1G74DP", g, {1: "ARM", 2: V33, 4: G, 5: "SAFE_OK", 6: "SAFE_RAW", 7: V33, 8: V33})
add("U12", "C6053", "74LVC08APW", g, {1: "PWM1", 2: "SAFE_OK", 3: "EN1", 4: "PWM2", 5: "SAFE_OK", 6: "EN2", 7: G, 8: "EN3", 9: "SAFE_OK", 10: "PWM3", 12: G, 13: G, 14: V33})
add("U13", "C7832", "SN74LVC1G08", g, {1: "MAIN_EN", 2: "SAFE_OK", 3: G, 4: "EN_MAIN", 5: V33})
for _ in range(3): C("100nF", V33, G, g)
for n in ("EN1", "EN2", "EN3", "EN_MAIN", "ARM"): R("10k", n, G, g)
add("D6", "C8598", "B5819W", g, {1: "TRIP_D", 2: "SAFE_RAW"})                 # МК может только выключить (проверка защиты), не может удержать включённой
for z in (1, 2, 3): C("100nF", "NTC%dP_A" % z, G, g)
R("10k", "ISENSE", "ISENSE_A", "3_drivers"); C("10nF", "ISENSE_A", G, "3_drivers")
add("D7", "C693503", "SMBJ5.0A", "5_power", {1: V5, 2: G})                    # пробой U5: закорачивает +5V, F2 перегорает
R("10k", "BOOT1", G, "6_mcu"); R("10k", "LCD_RST", G, "7_display"); skip("R")
R("1k", "TRIP_N", "TRIP_D", "4_protection"); C("1nF", "SAFE_RAW", G, "4_protection")     # v2.1: пробой D6 не мешает защите; помехи не дают ложной аварии

# ---------- v5: обрыв термистора отключает нагрев без программы ----------
# Вход компаратора выше 99,3 % от 3,3 В = датчика нет -> SAFE_RAW = 0 -> та же защёлка. Подтяжка датчиков 10 кОм (было 4,7): холодный датчик отличается от обрыва примерно до -10 °C
g = "4_protection"
add("U14", "C7978", "LMV339IDR", g, {1: "SAFE_RAW", 2: "SAFE_RAW", 3: V5, 4: "NTC1P_F", 5: "VREF_O", 6: "NTC2P_F", 7: "VREF_O", 8: "NTC3P_F", 9: "VREF_O", 10: G, 11: "VREF_O", 12: G, 14: "SAFE_RAW"})
C("100nF", V5, G, g); R("1k", V33, "VREF_O", g); R("150k", "VREF_O", G, g); C("100nF", "VREF_O", G, g)

# ---------- расстановка: place.json (мм, градусы); пока его нет - временная сетка ----------
import json, os
_pf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "place.json")
_pl = json.load(open(_pf, encoding="utf-8")) if os.path.exists(_pf) else {}
for _i, _p in enumerate(PARTS):
    _p["pcb"] = tuple(_pl[_p["ref"]]) + (1,) if _p["ref"] in _pl else (10 + (_i % 14) * 14, -20 - (_i // 14) * 14, 0, 1)

BOARD = dict(name="Omelette_01_CTRL", title="OmelettePro - controller", layers=2, size_mm=(160, 36), slots=[(31.8, 20.5, 39.0, 27.5)], holes=[(x, y, 3.2) for x, y in ((4, 4), (4, 32), (50, 32), (90, 32), (156, 32), (156, 4))], parts=PARTS,
             power_nets=[VB, V5, V33, "VBAT_IN"], gnd_nets=[G], pours=[], dnp=[RNF, "RT1", "RT2", "RT3"], sch_page_w=7000, sch_block_w=1650)

if __name__ == "__main__":
    from collections import Counter, defaultdict
    nets = defaultdict(list)
    for p in PARTS:
        for k, n in p["pins"].items(): nets[n].append(p["ref"] + "." + k[1:])
    print("деталей", len(PARTS), "цепей", len(nets), "номиналов", len({p["lcsc"] for p in PARTS}))
    print("цепи с одним выводом:", {n: v for n, v in nets.items() if len(v) < 2})
    print("DNP", RNF, "U7 свободны:", [i for i in range(1, 65) if i not in mcu])
