# RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ ВЕРСИЯ
# КОНФИГУРАЦИЯ И НАСТРОЙКИ

import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# 🔐 ОСНОВНЫЕ НАСТРОЙКИ
# ============================================================================

BOT_TOKEN = "8725383231:AAGcH3O7I0Ce22eJYXsOoeyZITa4Dgm_GIQ"
ADMIN_IDS = [5277185959, 5120305949]
BOT_NAME = "RF бот"
BOT_USERNAME = "@rf_mega_bot"

# База данных
DATABASE_URL = "sqlite+aiosqlite:///rf_bot.db"

# Настройки игры
STARTING_BALANCE = 1_000_000  # 1 млн ₽ стартовый капитал
STARTING_ENERGY = 100
MAX_ENERGY_BASE = 100
ENERGY_REGEN_RATE = 10  # энергии в минуту

# ============================================================================
# 👑 VIP УРОВНИ (31 УРОВЕНЬ: 0-30)
# ============================================================================

VIP_LEVELS = {
    0: {"name": "⭐ Новичок", "multiplier": 1, "energy_bonus": 0, "daily_bonus": 0, "price_rub": 0},
    1: {"name": "🥉 Бронзовый I", "multiplier": 2, "energy_bonus": 50, "daily_bonus": 10_000, "price_rub": 100},
    2: {"name": "🥉 Бронзовый II", "multiplier": 3, "energy_bonus": 100, "daily_bonus": 25_000, "price_rub": 250},
    3: {"name": "🥉 Бронзовый III", "multiplier": 4, "energy_bonus": 150, "daily_bonus": 50_000, "price_rub": 500},
    4: {"name": "🥈 Серебряный I", "multiplier": 5, "energy_bonus": 200, "daily_bonus": 100_000, "price_rub": 1_000},
    5: {"name": "🥈 Серебряный II", "multiplier": 6, "energy_bonus": 250, "daily_bonus": 150_000, "price_rub": 1_500},
    6: {"name": "🥈 Серебряный III", "multiplier": 8, "energy_bonus": 300, "daily_bonus": 200_000, "price_rub": 2_000},
    7: {"name": "🥇 Золотой I", "multiplier": 10, "energy_bonus": 400, "daily_bonus": 300_000, "price_rub": 2_500},
    8: {"name": "🥇 Золотой II", "multiplier": 12, "energy_bonus": 500, "daily_bonus": 400_000, "price_rub": 3_000},
    9: {"name": "🥇 Золотой III", "multiplier": 15, "energy_bonus": 600, "daily_bonus": 500_000, "price_rub": 4_000},
    10: {"name": "💎 Платиновый", "multiplier": 20, "energy_bonus": 700, "daily_bonus": 750_000, "price_rub": 5_000},
    11: {"name": "🔮 Алмазный I", "multiplier": 25, "energy_bonus": 900, "daily_bonus": 1_000_000, "price_rub": 7_500},
    12: {"name": "🔮 Алмазный II", "multiplier": 30, "energy_bonus": 1_100, "daily_bonus": 1_500_000, "price_rub": 10_000},
    13: {"name": "🔮 Алмазный III", "multiplier": 40, "energy_bonus": 1_400, "daily_bonus": 2_000_000, "price_rub": 15_000},
    14: {"name": "👑 Королевский", "multiplier": 50, "energy_bonus": 1_900, "daily_bonus": 3_000_000, "price_rub": 20_000},
    15: {"name": "⚡ Легендарный", "multiplier": 75, "energy_bonus": 2_900, "daily_bonus": 5_000_000, "price_rub": 30_000},
    16: {"name": "🌟 Мифический", "multiplier": 100, "energy_bonus": 4_900, "daily_bonus": 10_000_000, "price_rub": 40_000},
    17: {"name": "👹 Демонический", "multiplier": 150, "energy_bonus": 7_400, "daily_bonus": 20_000_000, "price_rub": 50_000},
    18: {"name": "😇 Божественный", "multiplier": 200, "energy_bonus": 9_900, "daily_bonus": 50_000_000, "price_rub": 75_000},
    19: {"name": "🌌 Космический", "multiplier": 300, "energy_bonus": 14_900, "daily_bonus": 100_000_000, "price_rub": 100_000},
    20: {"name": "🌀 Хаотический", "multiplier": 500, "energy_bonus": 24_900, "daily_bonus": 250_000_000, "price_rub": 150_000},
    21: {"name": "💀 Бессмертный", "multiplier": 750, "energy_bonus": 39_900, "daily_bonus": 500_000_000, "price_rub": 200_000},
    22: {"name": "🐉 Драконий", "multiplier": 1_000, "energy_bonus": 59_900, "daily_bonus": 1_000_000_000, "price_rub": 250_000},
    23: {"name": "👑 Императорский", "multiplier": 1_500, "energy_bonus": 79_900, "daily_bonus": 2_500_000_000, "price_rub": 300_000},
    24: {"name": "∞ Бесконечный", "multiplier": 2_500, "energy_bonus": 99_900, "daily_bonus": 5_000_000_000, "price_rub": 400_000},
    25: {"name": "🪐 Творец", "multiplier": 5_000, "energy_bonus": 149_900, "daily_bonus": 10_000_000_000, "price_rub": 500_000},
    26: {"name": "🌠 Архитектор", "multiplier": 10_000, "energy_bonus": 249_900, "daily_bonus": 25_000_000_000, "price_rub": 750_000},
    27: {"name": "🔥 Абсолют", "multiplier": 25_000, "energy_bonus": 499_900, "daily_bonus": 50_000_000_000, "price_rub": 1_000_000},
    28: {"name": "💎 Вседержитель", "multiplier": 50_000, "energy_bonus": 999_900, "daily_bonus": 100_000_000_000, "price_rub": 2_500_000},
    29: {"name": "👁️ Всевидящий", "multiplier": 100_000, "energy_bonus": 2_499_900, "daily_bonus": 250_000_000_000, "price_rub": 5_000_000},
    30: {"name": "🌀 Создатель", "multiplier": 250_000, "energy_bonus": 4_999_900, "daily_bonus": 1_000_000_000_000, "price_rub": 10_000_000},
}

# ============================================================================
# ⛏️ РЕСУРСЫ ШАХТЫ (30 ВИДОВ)
# ============================================================================

MINE_RESOURCES = {
    1: {"name": "🪨 Камень", "min_drop": 10, "max_drop": 50, "xp": 10, "price": 100, "energy_cost": 5},
    2: {"name": "⚙️ Железо", "min_drop": 8, "max_drop": 30, "xp": 20, "price": 500, "energy_cost": 8},
    3: {"name": "🥉 Медь", "min_drop": 8, "max_drop": 25, "xp": 25, "price": 800, "energy_cost": 10},
    4: {"name": "🥈 Серебро", "min_drop": 6, "max_drop": 20, "xp": 30, "price": 1_500, "energy_cost": 12},
    5: {"name": "🥇 Золото", "min_drop": 5, "max_drop": 15, "xp": 40, "price": 5_000, "energy_cost": 15},
    6: {"name": "💎 Алмаз", "min_drop": 4, "max_drop": 12, "xp": 60, "price": 25_000, "energy_cost": 20},
    7: {"name": "🔴 Рубин", "min_drop": 3, "max_drop": 10, "xp": 80, "price": 50_000, "energy_cost": 25},
    8: {"name": "🟢 Изумруд", "min_drop": 3, "max_drop": 10, "xp": 90, "price": 75_000, "energy_cost": 28},
    9: {"name": "🔵 Сапфир", "min_drop": 2, "max_drop": 8, "xp": 100, "price": 100_000, "energy_cost": 30},
    10: {"name": "💜 Аметист", "min_drop": 2, "max_drop": 8, "xp": 110, "price": 150_000, "energy_cost": 32},
    11: {"name": "⚪ Мифрил", "min_drop": 2, "max_drop": 6, "xp": 140, "price": 500_000, "energy_cost": 35},
    12: {"name": "🟡 Адамантий", "min_drop": 2, "max_drop": 5, "xp": 160, "price": 1_000_000, "energy_cost": 40},
    13: {"name": "⚫ Оникс", "min_drop": 2, "max_drop": 5, "xp": 180, "price": 2_500_000, "energy_cost": 45},
    14: {"name": "🔹 Титан", "min_drop": 1, "max_drop": 4, "xp": 200, "price": 5_000_000, "energy_cost": 50},
    15: {"name": "🌀 Обсидиан", "min_drop": 1, "max_drop": 3, "xp": 240, "price": 10_000_000, "energy_cost": 55},
    16: {"name": "✨ Эфириум", "min_drop": 1, "max_drop": 3, "xp": 300, "price": 25_000_000, "energy_cost": 60},
    17: {"name": "💠 Орихалк", "min_drop": 1, "max_drop": 2, "xp": 400, "price": 50_000_000, "energy_cost": 65},
    18: {"name": "🔥 Вулканит", "min_drop": 1, "max_drop": 2, "xp": 500, "price": 100_000_000, "energy_cost": 70},
    19: {"name": "❄️ Криолит", "min_drop": 1, "max_drop": 2, "xp": 600, "price": 250_000_000, "energy_cost": 75},
    20: {"name": "💎 Космит", "min_drop": 1, "max_drop": 1, "xp": 1_000, "price": 1_000_000_000, "energy_cost": 80},
    21: {"name": "⭐ Звездный", "min_drop": 1, "max_drop": 1, "xp": 2_000, "price": 5_000_000_000, "energy_cost": 85},
    22: {"name": "🌌 Хаотит", "min_drop": 1, "max_drop": 1, "xp": 5_000, "price": 25_000_000_000, "energy_cost": 90},
    23: {"name": "💀 Некротит", "min_drop": 1, "max_drop": 1, "xp": 10_000, "price": 100_000_000_000, "energy_cost": 95},
    24: {"name": "😇 Святит", "min_drop": 1, "max_drop": 1, "xp": 25_000, "price": 500_000_000_000, "energy_cost": 100},
    25: {"name": "👑 Королит", "min_drop": 1, "max_drop": 1, "xp": 50_000, "price": 2_500_000_000_000, "energy_cost": 110},
    26: {"name": "∞ Бесконечность", "min_drop": 1, "max_drop": 1, "xp": 100_000, "price": 10_000_000_000_000, "energy_cost": 120},
    27: {"name": "🔥 Абсолютит", "min_drop": 1, "max_drop": 1, "xp": 250_000, "price": 50_000_000_000_000, "energy_cost": 130},
    28: {"name": "💎 Создатель", "min_drop": 1, "max_drop": 1, "xp": 500_000, "price": 250_000_000_000_000, "energy_cost": 140},
    29: {"name": "👁️ Всевидящий", "min_drop": 1, "max_drop": 1, "xp": 1_000_000, "price": 1_000_000_000_000_000, "energy_cost": 150},
    30: {"name": "🌀 Изначальный", "min_drop": 1, "max_drop": 1, "xp": 5_000_000, "price": 10_000_000_000_000_000, "energy_cost": 160},
}

# ============================================================================
# 💼 ПРОФЕССИИ (60 ВИДОВ)
# ============================================================================

PROFESSIONS = {
    # Начальный уровень (1-10)
    1: {"name": "👷‍♂️ Строитель", "min_earn": 10_000, "max_earn": 25_000, "xp": 100, "cooldown": 300, "req_vip": 0},
    2: {"name": "🚕 Таксист", "min_earn": 15_000, "max_earn": 35_000, "xp": 120, "cooldown": 300, "req_vip": 0},
    3: {"name": "⚡ Электрик", "min_earn": 20_000, "max_earn": 45_000, "xp": 150, "cooldown": 300, "req_vip": 0},
    4: {"name": "💻 Программист", "min_earn": 30_000, "max_earn": 60_000, "xp": 180, "cooldown": 300, "req_vip": 0},
    5: {"name": "🏥 Врач", "min_earn": 40_000, "max_earn": 80_000, "xp": 200, "cooldown": 300, "req_vip": 0},
    6: {"name": "👨‍🍳 Повар", "min_earn": 25_000, "max_earn": 50_000, "xp": 150, "cooldown": 300, "req_vip": 0},
    7: {"name": "👨‍🌾 Фермер", "min_earn": 30_000, "max_earn": 60_000, "xp": 160, "cooldown": 300, "req_vip": 0},
    8: {"name": "👮‍♂️ Полицейский", "min_earn": 45_000, "max_earn": 90_000, "xp": 220, "cooldown": 300, "req_vip": 0},
    9: {"name": "👨‍🚒 Пожарный", "min_earn": 50_000, "max_earn": 100_000, "xp": 250, "cooldown": 300, "req_vip": 0},
    10: {"name": "👩‍🏫 Учитель", "min_earn": 35_000, "max_earn": 70_000, "xp": 180, "cooldown": 300, "req_vip": 0},
    # Средний уровень (11-30)
    11: {"name": "⛏️ Шахтер", "min_earn": 100_000, "max_earn": 200_000, "xp": 350, "cooldown": 300, "req_vip": 1},
    12: {"name": "🎨 Художник", "min_earn": 150_000, "max_earn": 300_000, "xp": 400, "cooldown": 300, "req_vip": 1},
    13: {"name": "🎤 Певец", "min_earn": 200_000, "max_earn": 400_000, "xp": 450, "cooldown": 300, "req_vip": 2},
    14: {"name": "⚽ Спортсмен", "min_earn": 300_000, "max_earn": 600_000, "xp": 500, "cooldown": 300, "req_vip": 2},
    15: {"name": "🧙‍♂️ Маг", "min_earn": 500_000, "max_earn": 1_000_000, "xp": 600, "cooldown": 300, "req_vip": 3},
    16: {"name": "⚔️ Воин", "min_earn": 750_000, "max_earn": 1_500_000, "xp": 700, "cooldown": 300, "req_vip": 3},
    17: {"name": "🏹 Лучник", "min_earn": 1_000_000, "max_earn": 2_000_000, "xp": 800, "cooldown": 300, "req_vip": 4},
    18: {"name": "👨‍🔬 Ученый", "min_earn": 1_500_000, "max_earn": 3_000_000, "xp": 900, "cooldown": 300, "req_vip": 4},
    19: {"name": "👨‍✈️ Пилот", "min_earn": 2_000_000, "max_earn": 4_000_000, "xp": 1_000, "cooldown": 300, "req_vip": 5},
    20: {"name": "🤵‍♂️ Банкир", "min_earn": 3_000_000, "max_earn": 6_000_000, "xp": 1_200, "cooldown": 300, "req_vip": 5},
    21: {"name": "🕵️ Детектив", "min_earn": 4_000_000, "max_earn": 8_000_000, "xp": 1_400, "cooldown": 300, "req_vip": 6},
    22: {"name": "🎭 Актер", "min_earn": 5_000_000, "max_earn": 10_000_000, "xp": 1_600, "cooldown": 300, "req_vip": 6},
    23: {"name": "📰 Журналист", "min_earn": 6_000_000, "max_earn": 12_000_000, "xp": 1_800, "cooldown": 300, "req_vip": 7},
    24: {"name": "🏛️ Адвокат", "min_earn": 8_000_000, "max_earn": 16_000_000, "xp": 2_000, "cooldown": 300, "req_vip": 7},
    25: {"name": "🏗️ Инженер", "min_earn": 10_000_000, "max_earn": 20_000_000, "xp": 2_200, "cooldown": 300, "req_vip": 8},
    26: {"name": "🧬 Биолог", "min_earn": 12_000_000, "max_earn": 24_000_000, "xp": 2_400, "cooldown": 300, "req_vip": 8},
    27: {"name": "🔭 Астроном", "min_earn": 15_000_000, "max_earn": 30_000_000, "xp": 2_600, "cooldown": 300, "req_vip": 9},
    28: {"name": "🎮 Геймдевелопер", "min_earn": 20_000_000, "max_earn": 40_000_000, "xp": 2_800, "cooldown": 300, "req_vip": 9},
    29: {"name": "🤖 Робототехник", "min_earn": 25_000_000, "max_earn": 50_000_000, "xp": 3_000, "cooldown": 300, "req_vip": 10},
    30: {"name": "🧠 Нейроученый", "min_earn": 30_000_000, "max_earn": 60_000_000, "xp": 3_200, "cooldown": 300, "req_vip": 10},
    # Высокий уровень (31-60)
    31: {"name": "🦸‍♂️ Супергерой", "min_earn": 10_000_000, "max_earn": 20_000_000, "xp": 2_000, "cooldown": 300, "req_vip": 1},
    32: {"name": "🛸 Космонавт", "min_earn": 25_000_000, "max_earn": 50_000_000, "xp": 3_000, "cooldown": 300, "req_vip": 3},
    33: {"name": "🐉 Драконовластелин", "min_earn": 50_000_000, "max_earn": 100_000_000, "xp": 5_000, "cooldown": 300, "req_vip": 5},
    34: {"name": "👑 Император", "min_earn": 100_000_000, "max_earn": 200_000_000, "xp": 7_500, "cooldown": 300, "req_vip": 8},
    35: {"name": "🌌 Повелитель галактик", "min_earn": 250_000_000, "max_earn": 500_000_000, "xp": 10_000, "cooldown": 300, "req_vip": 10},
    36: {"name": "🌀 Властелин хаоса", "min_earn": 500_000_000, "max_earn": 1_000_000_000, "xp": 15_000, "cooldown": 300, "req_vip": 12},
    37: {"name": "😇 Архангел", "min_earn": 1_000_000_000, "max_earn": 2_000_000_000, "xp": 25_000, "cooldown": 300, "req_vip": 15},
    38: {"name": "💀 Жнец душ", "min_earn": 2_500_000_000, "max_earn": 5_000_000_000, "xp": 40_000, "cooldown": 300, "req_vip": 18},
    39: {"name": "🪐 Творец миров", "min_earn": 5_000_000_000, "max_earn": 10_000_000_000, "xp": 60_000, "cooldown": 300, "req_vip": 20},
    40: {"name": "∞ Бесконечный", "min_earn": 10_000_000_000, "max_earn": 25_000_000_000, "xp": 100_000, "cooldown": 300, "req_vip": 25},
    41: {"name": "🔮 Пророк", "min_earn": 15_000_000_000, "max_earn": 30_000_000_000, "xp": 120_000, "cooldown": 300, "req_vip": 26},
    42: {"name": "⚡ Молниеносец", "min_earn": 20_000_000_000, "max_earn": 40_000_000_000, "xp": 140_000, "cooldown": 300, "req_vip": 26},
    43: {"name": "🌊 Повелитель вод", "min_earn": 25_000_000_000, "max_earn": 50_000_000_000, "xp": 160_000, "cooldown": 300, "req_vip": 27},
    44: {"name": "🔥 Владыка огня", "min_earn": 30_000_000_000, "max_earn": 60_000_000_000, "xp": 180_000, "cooldown": 300, "req_vip": 27},
    45: {"name": "🌍 Хранитель земли", "min_earn": 35_000_000_000, "max_earn": 70_000_000_000, "xp": 200_000, "cooldown": 300, "req_vip": 28},
    46: {"name": "💨 Повелитель ветра", "min_earn": 40_000_000_000, "max_earn": 80_000_000_000, "xp": 220_000, "cooldown": 300, "req_vip": 28},
    47: {"name": "🌟 Звездочет", "min_earn": 45_000_000_000, "max_earn": 90_000_000_000, "xp": 240_000, "cooldown": 300, "req_vip": 29},
    48: {"name": "🌌 Наблюдатель", "min_earn": 50_000_000_000, "max_earn": 100_000_000_000, "xp": 260_000, "cooldown": 300, "req_vip": 29},
    49: {"name": "⏱️ Хранитель времени", "min_earn": 60_000_000_000, "max_earn": 120_000_000_000, "xp": 280_000, "cooldown": 300, "req_vip": 30},
    50: {"name": "🌀 Разрушитель", "min_earn": 70_000_000_000, "max_earn": 140_000_000_000, "xp": 300_000, "cooldown": 300, "req_vip": 30},
    51: {"name": "✨ Созидатель", "min_earn": 80_000_000_000, "max_earn": 160_000_000_000, "xp": 320_000, "cooldown": 300, "req_vip": 30},
    52: {"name": "🎭 Маска", "min_earn": 90_000_000_000, "max_earn": 180_000_000_000, "xp": 340_000, "cooldown": 300, "req_vip": 30},
    53: {"name": "🎪 Фокусник", "min_earn": 100_000_000_000, "max_earn": 200_000_000_000, "xp": 360_000, "cooldown": 300, "req_vip": 30},
    54: {"name": "🎯 Снайпер", "min_earn": 110_000_000_000, "max_earn": 220_000_000_000, "xp": 380_000, "cooldown": 300, "req_vip": 30},
    55: {"name": "🛡️ Защитник", "min_earn": 120_000_000_000, "max_earn": 240_000_000_000, "xp": 400_000, "cooldown": 300, "req_vip": 30},
    56: {"name": "⚔️ Паладин", "min_earn": 130_000_000_000, "max_earn": 260_000_000_000, "xp": 420_000, "cooldown": 300, "req_vip": 30},
    57: {"name": "🧙‍♀️ Ведьма", "min_earn": 140_000_000_000, "max_earn": 280_000_000_000, "xp": 440_000, "cooldown": 300, "req_vip": 30},
    58: {"name": "🧛 Вампир", "min_earn": 150_000_000_000, "max_earn": 300_000_000_000, "xp": 460_000, "cooldown": 300, "req_vip": 30},
    59: {"name": "🧚 Фея", "min_earn": 160_000_000_000, "max_earn": 320_000_000_000, "xp": 480_000, "cooldown": 300, "req_vip": 30},
    60: {"name": "👼 Ангел", "min_earn": 170_000_000_000, "max_earn": 340_000_000_000, "xp": 500_000, "cooldown": 300, "req_vip": 30},
}

# ============================================================================
# 🗡️ МЕЧИ (30 УРОВНЕЙ)
# ============================================================================

SWORDS = {
    1: {"name": "🗡️ Деревянный", "damage": 5, "upgrade_cost": 0, "req_resources": {}},
    2: {"name": "🗡️ Каменный", "damage": 10, "upgrade_cost": 5_000, "req_resources": {1: 50}},
    3: {"name": "🗡️ Медный", "damage": 15, "upgrade_cost": 25_000, "req_resources": {1: 100, 2: 30, 3: 20}},
    4: {"name": "🗡️ Железный", "damage": 22, "upgrade_cost": 100_000, "req_resources": {1: 200, 2: 80, 3: 40}},
    5: {"name": "🗡️ Серебряный", "damage": 30, "upgrade_cost": 300_000, "req_resources": {1: 400, 2: 150, 4: 20}},
    6: {"name": "🗡️ Золотой", "damage": 40, "upgrade_cost": 1_000_000, "req_resources": {1: 600, 2: 300, 5: 30}},
    7: {"name": "🗡️ Алмазный", "damage": 55, "upgrade_cost": 5_000_000, "req_resources": {1: 1_000, 2: 500, 6: 10}},
    8: {"name": "🗡️ Рубиновый", "damage": 75, "upgrade_cost": 15_000_000, "req_resources": {1: 1_500, 2: 800, 7: 10}},
    9: {"name": "🗡️ Изумрудный", "damage": 100, "upgrade_cost": 35_000_000, "req_resources": {1: 2_500, 2: 1_200, 8: 10}},
    10: {"name": "🗡️ Сапфировый", "damage": 130, "upgrade_cost": 75_000_000, "req_resources": {1: 3_500, 2: 1_600, 9: 10}},
    11: {"name": "🗡️ Аметистовый", "damage": 170, "upgrade_cost": 150_000_000, "req_resources": {1: 5_000, 2: 2_500, 10: 10}},
    12: {"name": "🗡️ Мифриловый", "damage": 220, "upgrade_cost": 300_000_000, "req_resources": {1: 7_500, 2: 3_500, 11: 5}},
    13: {"name": "🗡️ Адамантиевый", "damage": 280, "upgrade_cost": 600_000_000, "req_resources": {1: 10_000, 2: 5_000, 12: 5}},
    14: {"name": "🗡️ Ониксовый", "damage": 350, "upgrade_cost": 1_200_000_000, "req_resources": {1: 15_000, 2: 7_500, 13: 5}},
    15: {"name": "🗡️ Титановый", "damage": 450, "upgrade_cost": 2_500_000_000, "req_resources": {1: 25_000, 2: 10_000, 14: 5}},
    16: {"name": "🗡️ Обсидиановый", "damage": 600, "upgrade_cost": 5_000_000_000, "req_resources": {1: 40_000, 2: 15_000, 15: 5}},
    17: {"name": "🗡️ Легендарный", "damage": 800, "upgrade_cost": 10_000_000_000, "req_resources": {1: 60_000, 2: 25_000, 6: 30, 7: 15}},
    18: {"name": "🗡️ Божественный", "damage": 1_100, "upgrade_cost": 25_000_000_000, "req_resources": {1: 100_000, 2: 40_000, 6: 60, 7: 30, 11: 10}},
    19: {"name": "🗡️ Космический", "damage": 1_500, "upgrade_cost": 50_000_000_000, "req_resources": {1: 200_000, 2: 80_000, 6: 100, 7: 50, 11: 20}},
    20: {"name": "🗡️ Хаотический", "damage": 2_500, "upgrade_cost": 100_000_000_000, "req_resources": {1: 500_000, 2: 200_000, 6: 200, 7: 100, 11: 50}},
    21: {"name": "🗡️ Клинок творца", "damage": 5_000, "upgrade_cost": 250_000_000_000, "req_resources": {1: 1_000_000, 2: 500_000, 6: 500, 7: 250, 11: 100}},
    22: {"name": "🗡️ Абсолютный", "damage": 10_000, "upgrade_cost": 500_000_000_000, "req_resources": {1: 2_000_000, 2: 1_000_000, 6: 1_000, 7: 500, 11: 250}},
    23: {"name": "🗡️ Бесконечный", "damage": 25_000, "upgrade_cost": 1_000_000_000_000, "req_resources": {1: 5_000_000, 2: 2_000_000, 6: 2_500, 7: 1_000, 11: 500}},
    24: {"name": "🗡️ Бездны", "damage": 50_000, "upgrade_cost": 2_500_000_000_000, "req_resources": {1: 10_000_000, 2: 5_000_000, 6: 5_000, 7: 2_500, 11: 1_000}},
    25: {"name": "🗡️ Вселенной", "damage": 100_000, "upgrade_cost": 5_000_000_000_000, "req_resources": {1: 25_000_000, 2: 10_000_000, 6: 10_000, 7: 5_000, 11: 2_500}},
    26: {"name": "🗡️ Создателя", "damage": 250_000, "upgrade_cost": 10_000_000_000_000, "req_resources": {1: 50_000_000, 2: 25_000_000, 6: 25_000, 7: 10_000, 11: 5_000}},
    27: {"name": "🗡️ Архитектора", "damage": 500_000, "upgrade_cost": 25_000_000_000_000, "req_resources": {1: 100_000_000, 2: 50_000_000, 6: 50_000, 7: 25_000, 11: 10_000}},
    28: {"name": "🗡️ Вседержителя", "damage": 1_000_000, "upgrade_cost": 50_000_000_000_000, "req_resources": {1: 250_000_000, 2: 100_000_000, 6: 100_000, 7: 50_000, 11: 25_000}},
    29: {"name": "🗡️ Всевидящего", "damage": 5_000_000, "upgrade_cost": 100_000_000_000_000, "req_resources": {1: 500_000_000, 2: 250_000_000, 6: 250_000, 7: 100_000, 11: 50_000}},
    30: {"name": "🗡️ Изначальный", "damage": 25_000_000, "upgrade_cost": 500_000_000_000_000, "req_resources": {1: 1_000_000_000, 2: 500_000_000, 6: 1_000_000, 7: 500_000, 11: 250_000}},
}

# ============================================================================
# 👹 БОССЫ (15 ВИДОВ)
# ============================================================================

BOSSES = {
    1: {"name": "🧟 Гоблин-шаман", "hp": 100_000, "reward": 5_000_000, "xp_reward": 10_000, "hit_reward": 50_000, "top1_percent": 30},
    2: {"name": "🗿 Горный тролль", "hp": 250_000, "reward": 15_000_000, "xp_reward": 25_000, "hit_reward": 150_000, "top1_percent": 30},
    3: {"name": "🐉 Огненный дракон", "hp": 500_000, "reward": 50_000_000, "xp_reward": 50_000, "hit_reward": 500_000, "top1_percent": 30},
    4: {"name": "💀 Лич-некромант", "hp": 1_000_000, "reward": 100_000_000, "xp_reward": 100_000, "hit_reward": 1_000_000, "top1_percent": 30},
    5: {"name": "👹 Архидемон", "hp": 2_500_000, "reward": 250_000_000, "xp_reward": 250_000, "hit_reward": 2_500_000, "top1_percent": 30},
    6: {"name": "🐲 Древний дракон", "hp": 5_000_000, "reward": 500_000_000, "xp_reward": 500_000, "hit_reward": 5_000_000, "top1_percent": 30},
    7: {"name": "😈 Повелитель бездны", "hp": 10_000_000, "reward": 1_000_000_000, "xp_reward": 1_000_000, "hit_reward": 10_000_000, "top1_percent": 30},
    8: {"name": "👑 Король-лич", "hp": 25_000_000, "reward": 2_500_000_000, "xp_reward": 2_500_000, "hit_reward": 25_000_000, "top1_percent": 30},
    9: {"name": "🌌 Космический ужас", "hp": 50_000_000, "reward": 5_000_000_000, "xp_reward": 5_000_000, "hit_reward": 50_000_000, "top1_percent": 30},
    10: {"name": "🌀 Хаосит", "hp": 100_000_000, "reward": 10_000_000_000, "xp_reward": 10_000_000, "hit_reward": 100_000_000, "top1_percent": 30},
    11: {"name": "💀 Некротит", "hp": 250_000_000, "reward": 25_000_000_000, "xp_reward": 25_000_000, "hit_reward": 250_000_000, "top1_percent": 30},
    12: {"name": "😇 Святит", "hp": 500_000_000, "reward": 50_000_000_000, "xp_reward": 50_000_000, "hit_reward": 500_000_000, "top1_percent": 30},
    13: {"name": "👑 Королит", "hp": 1_000_000_000, "reward": 100_000_000_000, "xp_reward": 100_000_000, "hit_reward": 1_000_000_000, "top1_percent": 30},
    14: {"name": "∞ Бесконечный", "hp": 2_500_000_000, "reward": 250_000_000_000, "xp_reward": 250_000_000, "hit_reward": 2_500_000_000, "top1_percent": 30},
    15: {"name": "🌀 Абсолют", "hp": 10_000_000_000, "reward": 1_000_000_000_000, "xp_reward": 1_000_000_000, "hit_reward": 10_000_000_000, "top1_percent": 30},
}

# ============================================================================
# 🎰 КАЗИНО ИГРЫ (13 ВИДОВ)
# ============================================================================

CASINO_GAMES = {
    "roulette": {"name": "🎡 Рулетка", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 350_000_000, "rtp": 97},
    "slots": {"name": "🎰 Слоты", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 95},
    "dice": {"name": "🎲 Кости", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 20_000_000, "rtp": 98},
    "blackjack": {"name": "🃏 Блэкджек", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 25_000_000, "rtp": 99},
    "crash": {"name": "⚡ Краш", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000, "rtp": 96},
    "guess_number": {"name": "🎯 Угадай число", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 25_000_000, "rtp": 94},
    "coin_flip": {"name": "🪙 Орел/Решка", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 10_000_000, "rtp": 98},
    "poker": {"name": "🎰 Покер", "min_bet": 50_000, "max_bet": 50_000_000, "max_win": 100_000_000, "rtp": 97},
    "baccarat": {"name": "🎰 Баккара", "min_bet": 20_000, "max_bet": 20_000_000, "max_win": 39_000_000, "rtp": 98},
    "craps": {"name": "🎲 Крэпс", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 20_000_000, "rtp": 98},
    "wheel": {"name": "🎡 Колесо", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 95},
    "keno": {"name": "🎯 Кено", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 93},
    "horse_racing": {"name": "🏇 Скачки", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000, "rtp": 94},
}

# ============================================================================
# 🎁 ДОНАТ НАБОРЫ
# ============================================================================

DONATE_PACKS = {
    # Базовые наборы
    1: {"name": "🎁 Стартовый", "price_rub": 50, "coins": 500_000, "gems": 500, "items": {"energy_potion_small": 5}},
    2: {"name": "⛏️ Шахтерский", "price_rub": 100, "coins": 1_000_000, "gems": 1_000, "items": {"stone": 1000, "iron": 500}},
    3: {"name": "⚔️ Воинский", "price_rub": 150, "coins": 2_000_000, "gems": 2_000, "items": {"iron_sword": 1, "iron_shield": 1}},
    4: {"name": "🔮 Магический", "price_rub": 200, "coins": 3_000_000, "gems": 3_000, "items": {"magic_potion": 10}},
    5: {"name": "💎 Алмазный", "price_rub": 500, "coins": 10_000_000, "gems": 10_000, "items": {"diamond": 100}},
    6: {"name": "🌟 Легендарный", "price_rub": 1_000, "coins": 25_000_000, "gems": 25_000, "items": {"legendary_sword": 1, "legendary_case": 10}},
    # VIP наборы
    7: {"name": "👑 VIP 1 месяц", "price_rub": 1_500, "vip_level": 5, "vip_days": 30, "coins": 5_000_000, "gems": 5_000},
    8: {"name": "👑 VIP 3 месяца", "price_rub": 4_000, "vip_level": 8, "vip_days": 90, "coins": 20_000_000, "gems": 20_000},
    9: {"name": "👑 VIP 6 месяцев", "price_rub": 7_000, "vip_level": 10, "vip_days": 180, "coins": 50_000_000, "gems": 50_000},
    10: {"name": "👑 VIP 1 год", "price_rub": 10_000, "vip_level": 12, "vip_days": 365, "coins": 100_000_000, "gems": 100_000},
    11: {"name": "👑 VIP навсегда", "price_rub": 25_000, "vip_level": 15, "vip_days": 99999, "coins": 500_000_000, "gems": 500_000},
    # Премиум наборы
    12: {"name": "🏆 Мега набор", "price_rub": 15_000, "vip_level": 10, "vip_days": 30, "coins": 100_000_000, "gems": 100_000, "items": {"legendary_case": 5, "business_1": 3}},
    13: {"name": "💀 Бессмертный", "price_rub": 25_000, "vip_level": 15, "vip_days": 90, "coins": 500_000_000, "gems": 500_000, "items": {"legendary_case": 10, "business_2": 5}},
    14: {"name": "🌌 Космический", "price_rub": 50_000, "vip_level": 20, "vip_days": 180, "coins": 2_500_000_000, "gems": 2_500_000, "items": {"cosmic_case": 25, "all_businesses": 1}},
    15: {"name": "👑 Имперский", "price_rub": 75_000, "vip_level": 25, "vip_days": 365, "coins": 10_000_000_000, "gems": 10_000_000, "items": {"divine_case": 50, "all_weapons": 1}},
    16: {"name": "🌀 Абсолютный", "price_rub": 100_000, "vip_level": 30, "vip_days": 99999, "coins": 100_000_000_000, "gems": 100_000_000, "items": {"absolute_case": 100, "everything": 1}},
}

# ============================================================================
# 🏪 МАГАЗИН
# ============================================================================

SHOP_POTIONS = {
    1: {"name": "⚡ Малое зелье энергии", "price": 10_000, "effect": "energy", "value": 100},
    2: {"name": "⚡ Среднее зелье энергии", "price": 25_000, "effect": "energy", "value": 250},
    3: {"name": "⚡ Большое зелье энергии", "price": 50_000, "effect": "energy", "value": 500},
    4: {"name": "⚡ Мега зелье энергии", "price": 100_000, "effect": "energy", "value": 1_000},
    5: {"name": "⚡ Титан зелье энергии", "price": 250_000, "effect": "energy", "value": 2_500},
    6: {"name": "⚡ Божественное зелье", "price": 1_000_000, "effect": "energy", "value": 10_000},
    7: {"name": "💪 Зелье силы", "price": 100_000, "effect": "attack_boost", "value": 100, "duration": 3600},
    8: {"name": "🛡️ Зелье защиты", "price": 100_000, "effect": "defense_boost", "value": 100, "duration": 3600},
    9: {"name": "🍀 Зелье удачи", "price": 250_000, "effect": "luck_boost", "value": 200, "duration": 3600},
    10: {"name": "📚 Зелье опыта", "price": 500_000, "effect": "xp_boost", "value": 300, "duration": 3600},
}

SHOP_CASES = {
    1: {"name": "📦 Обычный", "price": 500_000, "legendary_chance": 1, "max_prize": 10_000_000},
    2: {"name": "🔮 Редкий", "price": 2_500_000, "legendary_chance": 5, "max_prize": 50_000_000},
    3: {"name": "💎 Эпический", "price": 10_000_000, "legendary_chance": 15, "max_prize": 250_000_000},
    4: {"name": "🌟 Легендарный", "price": 50_000_000, "legendary_chance": 30, "max_prize": 1_000_000_000},
    5: {"name": "👑 Божественный", "price": 250_000_000, "legendary_chance": 50, "max_prize": 10_000_000_000},
    6: {"name": "🌌 Космический", "price": 1_000_000_000, "legendary_chance": 75, "max_prize": 100_000_000_000},
    7: {"name": "∞ Абсолютный", "price": 10_000_000_000, "legendary_chance": 100, "max_prize": 1_000_000_000_000},
}

SHOP_BUSINESSES = {
    1: {"name": "🏪 Маленький магазин", "price": 1_000_000, "income_per_hour": 100_000},
    2: {"name": "🏭 Ресторан", "price": 5_000_000, "income_per_hour": 500_000},
    3: {"name": "🏭 Завод", "price": 25_000_000, "income_per_hour": 2_500_000},
    4: {"name": "🏢 Корпорация", "price": 100_000_000, "income_per_hour": 10_000_000},
    5: {"name": "🏰 Мегакорпорация", "price": 500_000_000, "income_per_hour": 50_000_000},
    6: {"name": "👑 Империя", "price": 2_500_000_000, "income_per_hour": 250_000_000},
    7: {"name": "🌌 Галактика", "price": 10_000_000_000, "income_per_hour": 1_000_000_000},
    8: {"name": "∞ Вселенная", "price": 50_000_000_000, "income_per_hour": 5_000_000_000},
}

# ============================================================================
# 🐉 ПИТОМЦЫ (30 ВИДОВ)
# ============================================================================

PETS = {
    1: {"name": "🐶 Щенок", "rarity": "common", "bonus_type": "coins", "bonus_value": 5, "evolution": 2},
    2: {"name": "🐕 Собака", "rarity": "common", "bonus_type": "coins", "bonus_value": 10, "evolution": 3},
    3: {"name": "🐺 Волк", "rarity": "uncommon", "bonus_type": "coins", "bonus_value": 20, "evolution": 4},
    4: {"name": "🦊 Лиса", "rarity": "uncommon", "bonus_type": "luck", "bonus_value": 5, "evolution": 5},
    5: {"name": "🐱 Кот", "rarity": "common", "bonus_type": "energy", "bonus_value": 10, "evolution": 6},
    6: {"name": "🐈 Рыжий кот", "rarity": "uncommon", "bonus_type": "energy", "bonus_value": 20, "evolution": 7},
    7: {"name": "🐯 Тигр", "rarity": "rare", "bonus_type": "attack", "bonus_value": 25, "evolution": 8},
    8: {"name": "🦁 Лев", "rarity": "epic", "bonus_type": "attack", "bonus_value": 50, "evolution": 9},
    9: {"name": "🐲 Дракончик", "rarity": "legendary", "bonus_type": "all", "bonus_value": 10, "evolution": 10},
    10: {"name": "🐉 Дракон", "rarity": "mythic", "bonus_type": "all", "bonus_value": 25, "evolution": None},
    11: {"name": "🦅 Орел", "rarity": "rare", "bonus_type": "xp", "bonus_value": 20, "evolution": None},
    12: {"name": "🦉 Сова", "rarity": "uncommon", "bonus_type": "xp", "bonus_value": 15, "evolution": None},
    13: {"name": "🦇 Летучая мышь", "rarity": "common", "bonus_type": "luck", "bonus_value": 5, "evolution": None},
    14: {"name": "🐍 Змея", "rarity": "uncommon", "bonus_type": "crit", "bonus_value": 5, "evolution": 15},
    15: {"name": "🐍 Кобра", "rarity": "rare", "bonus_type": "crit", "bonus_value": 15, "evolution": None},
    16: {"name": "🦎 Ящерица", "rarity": "common", "bonus_type": "defense", "bonus_value": 5, "evolution": None},
    17: {"name": "🐢 Черепаха", "rarity": "uncommon", "bonus_type": "defense", "bonus_value": 15, "evolution": None},
    18: {"name": "🦀 Краб", "rarity": "common", "bonus_type": "defense", "bonus_value": 8, "evolution": None},
    19: {"name": "🐙 Осьминог", "rarity": "rare", "bonus_type": "luck", "bonus_value": 20, "evolution": None},
    20: {"name": "🦑 Кальмар", "rarity": "epic", "bonus_type": "luck", "bonus_value": 35, "evolution": None},
    21: {"name": "🦄 Единорог", "rarity": "legendary", "bonus_type": "all", "bonus_value": 30, "evolution": None},
    22: {"name": "🦚 Павлин", "rarity": "rare", "bonus_type": "charisma", "bonus_value": 20, "evolution": None},
    23: {"name": "🦩 Фламинго", "rarity": "uncommon", "bonus_type": "charisma", "bonus_value": 10, "evolution": None},
    24: {"name": "🐘 Слон", "rarity": "epic", "bonus_type": "hp", "bonus_value": 100, "evolution": None},
    25: {"name": "🦏 Носорог", "rarity": "rare", "bonus_type": "hp", "bonus_value": 50, "evolution": None},
    26: {"name": "🦛 Бегемот", "rarity": "uncommon", "bonus_type": "hp", "bonus_value": 30, "evolution": None},
    27: {"name": "🦍 Горилла", "rarity": "epic", "bonus_type": "attack", "bonus_value": 40, "evolution": None},
    28: {"name": "🦓 Зебра", "rarity": "uncommon", "bonus_type": "speed", "bonus_value": 15, "evolution": None},
    29: {"name": "🦒 Жираф", "rarity": "rare", "bonus_type": "vision", "bonus_value": 20, "evolution": None},
    30: {"name": "🦕 Динозавр", "rarity": "mythic", "bonus_type": "all", "bonus_value": 50, "evolution": None},
}

# ============================================================================
# ✨ РУНЫ (25 ВИДОВ)
# ============================================================================

RUNES = {
    1: {"name": "ᚠ Феху", "type": "coins", "bonus": 5, "rarity": "common"},
    2: {"name": "ᚢ Уруз", "type": "strength", "bonus": 5, "rarity": "common"},
    3: {"name": "ᚦ Турисаз", "type": "protection", "bonus": 5, "rarity": "common"},
    4: {"name": "ᚨ Ансуз", "type": "wisdom", "bonus": 5, "rarity": "uncommon"},
    5: {"name": "ᚱ Райдо", "type": "travel", "bonus": 5, "rarity": "uncommon"},
    6: {"name": "ᚲ Кеназ", "type": "fire", "bonus": 10, "rarity": "uncommon"},
    7: {"name": "ᚷ Гебо", "type": "gift", "bonus": 10, "rarity": "rare"},
    8: {"name": "ᚹ Вуньо", "type": "joy", "bonus": 10, "rarity": "rare"},
    9: {"name": "ᚺ Хагалаз", "type": "hail", "bonus": 15, "rarity": "rare"},
    10: {"name": "ᚾ Наутиз", "type": "need", "bonus": 15, "rarity": "epic"},
    11: {"name": "ᛁ Иса", "type": "ice", "bonus": 15, "rarity": "epic"},
    12: {"name": "ᛃ Йера", "type": "harvest", "bonus": 20, "rarity": "epic"},
    13: {"name": "ᛇ Эйваз", "type": "yew", "bonus": 20, "rarity": "legendary"},
    14: {"name": "ᛈ Пертро", "type": "mystery", "bonus": 20, "rarity": "legendary"},
    15: {"name": "ᛉ Альгиз", "type": "protection", "bonus": 25, "rarity": "legendary"},
    16: {"name": "ᛋ Соулу", "type": "sun", "bonus": 25, "rarity": "mythic"},
    17: {"name": "ᛏ Тиваз", "type": "warrior", "bonus": 25, "rarity": "mythic"},
    18: {"name": "ᛒ Беркана", "type": "growth", "bonus": 30, "rarity": "mythic"},
    19: {"name": "ᛖ Эваз", "type": "movement", "bonus": 30, "rarity": "mythic"},
    20: {"name": "ᛗ Манназ", "type": "human", "bonus": 30, "rarity": "mythic"},
    21: {"name": "ᛚ Лагуз", "type": "water", "bonus": 35, "rarity": "mythic"},
    22: {"name": "ᛝ Ингуз", "type": "fertility", "bonus": 35, "rarity": "mythic"},
    23: {"name": "ᛟ Одал", "type": "heritage", "bonus": 40, "rarity": "mythic"},
    24: {"name": "ᛞ Дагаз", "type": "day", "bonus": 40, "rarity": "mythic"},
    25: {"name": "ᛟ Омега", "type": "ultimate", "bonus": 50, "rarity": "divine"},
}

# ============================================================================
# 🏆 ДОСТИЖЕНИЯ (50+)
# ============================================================================

ACHIEVEMENTS = {
    1: {"name": "Первые шаги", "description": "Начать игру", "reward": 100_000, "condition": "start_game"},
    2: {"name": "Шахтер", "description": "Добыть 1000 ресурсов", "reward": 500_000, "condition": "mine_1000"},
    3: {"name": "Работяга", "description": "Выполнить 100 работ", "reward": 1_000_000, "condition": "work_100"},
    4: {"name": "Богач", "description": "Накопить 10 млн ₽", "reward": 5_000_000, "condition": "balance_10m"},
    5: {"name": "Миллионер", "description": "Накопить 100 млн ₽", "reward": 25_000_000, "condition": "balance_100m"},
    6: {"name": "Мультимиллионер", "description": "Накопить 1 млрд ₽", "reward": 100_000_000, "condition": "balance_1b"},
    7: {"name": "VIP новичок", "description": "Получить VIP 1 уровня", "reward": 1_000_000, "condition": "vip_1"},
    8: {"name": "VIP мастер", "description": "Получить VIP 10 уровня", "reward": 50_000_000, "condition": "vip_10"},
    9: {"name": "VIP легенда", "description": "Получить VIP 20 уровня", "reward": 250_000_000, "condition": "vip_20"},
    10: {"name": "VIP бог", "description": "Получить VIP 30 уровня", "reward": 1_000_000_000, "condition": "vip_30"},
    11: {"name": "Оружейник", "description": "Создать меч 10 уровня", "reward": 10_000_000, "condition": "sword_10"},
    12: {"name": "Легендарный воин", "description": "Создать меч 20 уровня", "reward": 100_000_000, "condition": "sword_20"},
    13: {"name": "Божественный воин", "description": "Создать меч 30 уровня", "reward": 1_000_000_000, "condition": "sword_30"},
    14: {"name": "Убийца боссов", "description": "Убить 10 боссов", "reward": 50_000_000, "condition": "boss_10"},
    15: {"name": "Охотник на драконов", "description": "Убить 50 боссов", "reward": 250_000_000, "condition": "boss_50"},
    16: {"name": "Легендарный охотник", "description": "Убить 100 боссов", "reward": 1_000_000_000, "condition": "boss_100"},
    17: {"name": "Коллекционер", "description": "Собрать 10 питомцев", "reward": 25_000_000, "condition": "pets_10"},
    18: {"name": "Дрессировщик", "description": "Собрать 20 питомцев", "reward": 100_000_000, "condition": "pets_20"},
    19: {"name": "Повелитель зверей", "description": "Собрать 30 питомцев", "reward": 500_000_000, "condition": "pets_30"},
    20: {"name": "Рунолог", "description": "Собрать 10 рун", "reward": 20_000_000, "condition": "runes_10"},
    21: {"name": "Мастер рун", "description": "Собрать 20 рун", "reward": 75_000_000, "condition": "runes_20"},
    22: {"name": "Верховный рунолог", "description": "Собрать 25 рун", "reward": 250_000_000, "condition": "runes_25"},
    23: {"name": "Бизнесмен", "description": "Купить 1 бизнес", "reward": 10_000_000, "condition": "business_1"},
    24: {"name": "Магнат", "description": "Купить 5 бизнесов", "reward": 50_000_000, "condition": "business_5"},
    25: {"name": "Олигарх", "description": "Купить все бизнесы", "reward": 250_000_000, "condition": "business_all"},
    26: {"name": "Игрок казино", "description": "Сыграть 100 раз в казино", "reward": 25_000_000, "condition": "casino_100"},
    27: {"name": "Счастливчик", "description": "Выиграть джекпот", "reward": 100_000_000, "condition": "jackpot"},
    28: {"name": "Азартный игрок", "description": "Выиграть 500 млн в казино", "reward": 250_000_000, "condition": "casino_win_500m"},
    29: {"name": "Основатель клана", "description": "Создать клан", "reward": 50_000_000, "condition": "clan_create"},
    30: {"name": "Лидер клана", "description": "Достичь 10 уровня клана", "reward": 200_000_000, "condition": "clan_level_10"},
    31: {"name": "Легендарный лидер", "description": "Достичь 50 уровня клана", "reward": 1_000_000_000, "condition": "clan_level_50"},
    32: {"name": "Семьянин", "description": "Вступить в брак", "reward": 25_000_000, "condition": "marriage"},
    33: {"name": "Счастливая пара", "description": "Быть в браке 30 дней", "reward": 100_000_000, "condition": "marriage_30days"},
    34: {"name": "Вечная любовь", "description": "Быть в браке 365 дней", "reward": 500_000_000, "condition": "marriage_365days"},
    35: {"name": "Ежедневный посетитель", "description": "Заходить 7 дней подряд", "reward": 10_000_000, "condition": "daily_7"},
    36: {"name": "Преданный игрок", "description": "Заходить 30 дней подряд", "reward": 50_000_000, "condition": "daily_30"},
    37: {"name": "Легендарная преданность", "description": "Заходить 365 дней подряд", "reward": 250_000_000, "condition": "daily_365"},
    38: {"name": "Торговец", "description": "Совершить 50 сделок на аукционе", "reward": 25_000_000, "condition": "auction_50"},
    39: {"name": "Биржевой магнат", "description": "Заработать 100 млн на акциях", "reward": 100_000_000, "condition": "stocks_100m"},
    40: {"name": "Криптоинвестор", "description": "Заработать 500 млн на криптовалютах", "reward": 250_000_000, "condition": "crypto_500m"},
    41: {"name": "Квестер", "description": "Выполнить 50 квестов", "reward": 50_000_000, "condition": "quest_50"},
    42: {"name": "Герой", "description": "Выполнить 200 квестов", "reward": 200_000_000, "condition": "quest_200"},
    43: {"name": "Легенда", "description": "Выполнить 500 квестов", "reward": 1_000_000_000, "condition": "quest_500"},
    44: {"name": "Донатер", "description": "Сделать первую покупку", "reward": 5_000_000, "condition": "donate_first"},
    45: {"name": "Щедрый донатер", "description": "Потратить 10 000 руб на донат", "reward": 50_000_000, "condition": "donate_10k"},
    46: {"name": "Мега донатер", "description": "Потратить 100 000 руб на донат", "reward": 500_000_000, "condition": "donate_100k"},
    47: {"name": "Кит", "description": "Потратить 1 000 000 руб на донат", "reward": 2_500_000_000, "condition": "donate_1m"},
    48: {"name": "Первое место", "description": "Занять 1 место в топе", "reward": 1_000_000_000, "condition": "top_1"},
    49: {"name": "Топ 10", "description": "Войти в топ-10", "reward": 250_000_000, "condition": "top_10"},
    50: {"name": "Топ 100", "description": "Войти в топ-100", "reward": 50_000_000, "condition": "top_100"},
    51: {"name": "АБСОЛЮТ", "description": "Получить все достижения", "reward": 10_000_000_000, "condition": "all_achievements"},
}

# ============================================================================
# 📊 НАСТРОЙКИ ИГРЫ
# ============================================================================

GAME_SETTINGS = {
    "mine_cooldown": 10,  # секунд
    "work_cooldown": 300,  # секунд (5 минут)
    "boss_spawn_interval": 3600,  # секунд (1 час)
    "boss_lifetime": 86400,  # секунд (24 часа)
    "energy_regen_rate": 1,  # ед. в секунду
    "daily_bonus_time": 86400,  # секунд (24 часа)
    "clan_create_cost": 100_000_000,  # ₽
    "marriage_cost": 10_000_000,  # ₽
    "auction_commission": 5,  # %
    "max_friends": 100,
    "max_clan_members": 50,
    "pet_max_level": 100,
    "rune_max_level": 50,
    "sword_max_level": 30,
    "vip_expire_check_interval": 3600,  # секунд
}

# ============================================================================
# 📈 АКЦИИ И КРИПТОВАЛЮТЫ
# ============================================================================

STOCKS = {
    "AAPL": {"name": "Apple Inc.", "base_price": 150_000, "volatility": 5},
    "GOOGL": {"name": "Alphabet Inc.", "base_price": 140_000, "volatility": 6},
    "MSFT": {"name": "Microsoft Corp.", "base_price": 380_000, "volatility": 4},
    "AMZN": {"name": "Amazon.com Inc.", "base_price": 180_000, "volatility": 7},
    "TSLA": {"name": "Tesla Inc.", "base_price": 250_000, "volatility": 10},
    "META": {"name": "Meta Platforms", "base_price": 500_000, "volatility": 8},
    "NVDA": {"name": "NVIDIA Corp.", "base_price": 800_000, "volatility": 12},
    "JPM": {"name": "JPMorgan Chase", "base_price": 190_000, "volatility": 3},
    "V": {"name": "Visa Inc.", "base_price": 280_000, "volatility": 4},
    "WMT": {"name": "Walmart Inc.", "base_price": 160_000, "volatility": 2},
}

CRYPTO = {
    "BTC": {"name": "Bitcoin", "base_price": 4_500_000_000, "volatility": 15},
    "ETH": {"name": "Ethereum", "base_price": 250_000_000, "volatility": 18},
    "BNB": {"name": "Binance Coin", "base_price": 30_000_000, "volatility": 12},
    "SOL": {"name": "Solana", "base_price": 10_000_000, "volatility": 20},
    "ADA": {"name": "Cardano", "base_price": 5_000_000, "volatility": 14},
    "XRP": {"name": "Ripple", "base_price": 6_000_000, "volatility": 16},
    "DOT": {"name": "Polkadot", "base_price": 7_000_000, "volatility": 15},
    "DOGE": {"name": "Dogecoin", "base_price": 1_000_000, "volatility": 25},
    "AVAX": {"name": "Avalanche", "base_price": 4_000_000, "volatility": 18},
    "LINK": {"name": "Chainlink", "base_price": 15_000_000, "volatility": 14},
}

# ============================================================================
# 🎉 ИВЕНТЫ
# ============================================================================

EVENT_TYPES = {
    "x2_coins": {"name": "x2 Монеты", "multiplier": 2, "duration": 86400},
    "x2_xp": {"name": "x2 Опыт", "multiplier": 2, "duration": 86400},
    "x2_resources": {"name": "x2 Ресурсы", "multiplier": 2, "duration": 86400},
    "x2_casino": {"name": "x2 Удача в казино", "multiplier": 2, "duration": 43200},
    "shop_discount": {"name": "Скидка в магазине", "multiplier": 0.7, "duration": 86400},
    "free_energy": {"name": "Бесплатная энергия", "multiplier": 1, "duration": 21600},
    "boss_x2": {"name": "x2 Награда за боссов", "multiplier": 2, "duration": 43200},
    "custom": {"name": "Кастомный ивент", "multiplier": 1, "duration": 0},
}

print("✅ Конфигурация RF BOT загружена!")
print(f"🤖 Бот: {BOT_NAME}")
print(f"👑 Админы: {len(ADMIN_IDS)}")
print(f"📊 VIP уровней: {len(VIP_LEVELS)}")
print(f"⛏️ Ресурсов: {len(MINE_RESOURCES)}")
print(f"💼 Профессий: {len(PROFESSIONS)}")
print(f"🗡️ Мечей: {len(SWORDS)}")
print(f"👹 Боссов: {len(BOSSES)}")
print(f"🎰 Игр казино: {len(CASINO_GAMES)}")
print(f"🎁 Донат наборов: {len(DONATE_PACKS)}")
print(f"🐉 Питомцев: {len(PETS)}")
print(f"✨ Рун: {len(RUNES)}")
print(f"🏆 Достижений: {len(ACHIEVEMENTS)}")
