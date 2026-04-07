# RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ КОНФИГУРАЦИЯ
# Полная настройка всей игры без кода через админку

import os
from typing import Dict, List, Any

# ============================================================================
# 🔐 ОСНОВНЫЕ НАСТРОЙКИ
# ============================================================================

BOT_TOKEN = "8725383231:AAGcH3O7I0Ce22eJYXsOoeyZITa4Dgm_GIQ"
BOT_NAME = "RF Bot"
ADMIN_IDS = [5277185959, 5120305949]
SUPER_ADMIN_ID = 5277185959

DATABASE_URL = "sqlite:///rf_bot_ultimate.db"
REDIS_URL = "redis://localhost:6379/0"

LOG_LEVEL = "INFO"
LOG_FILE = "logs/rf_bot.log"

# ============================================================================
# 👑 VIP УРОВНИ (30 УРОВНЕЙ) - РЕДАКТИРУЕТСЯ ЧЕРЕЗ АДМИНКУ
# ============================================================================

VIP_LEVELS: Dict[int, Dict[str, Any]] = {
    0: {"name": "⭐ Новичок", "multiplier": 1, "energy": 100, "daily_bonus": 0, "price": 0},
    1: {"name": "🥉 Бронзовый I", "multiplier": 2, "energy": 150, "daily_bonus": 10000, "price": 100},
    2: {"name": "🥉 Бронзовый II", "multiplier": 3, "energy": 200, "daily_bonus": 25000, "price": 250},
    3: {"name": "🥉 Бронзовый III", "multiplier": 4, "energy": 250, "daily_bonus": 50000, "price": 500},
    4: {"name": "🥈 Серебряный I", "multiplier": 5, "energy": 300, "daily_bonus": 100000, "price": 1000},
    5: {"name": "🥈 Серебряный II", "multiplier": 6, "energy": 350, "daily_bonus": 150000, "price": 1500},
    6: {"name": "🥈 Серебряный III", "multiplier": 8, "energy": 400, "daily_bonus": 200000, "price": 2000},
    7: {"name": "🥇 Золотой I", "multiplier": 10, "energy": 500, "daily_bonus": 300000, "price": 2500},
    8: {"name": "🥇 Золотой II", "multiplier": 12, "energy": 600, "daily_bonus": 400000, "price": 3000},
    9: {"name": "🥇 Золотой III", "multiplier": 15, "energy": 700, "daily_bonus": 500000, "price": 4000},
    10: {"name": "💎 Платиновый", "multiplier": 20, "energy": 800, "daily_bonus": 750000, "price": 5000},
    11: {"name": "🔮 Алмазный I", "multiplier": 25, "energy": 1000, "daily_bonus": 1000000, "price": 7500},
    12: {"name": "🔮 Алмазный II", "multiplier": 30, "energy": 1200, "daily_bonus": 1500000, "price": 10000},
    13: {"name": "🔮 Алмазный III", "multiplier": 40, "energy": 1500, "daily_bonus": 2000000, "price": 15000},
    14: {"name": "👑 Королевский", "multiplier": 50, "energy": 2000, "daily_bonus": 3000000, "price": 20000},
    15: {"name": "⚡ Легендарный", "multiplier": 75, "energy": 3000, "daily_bonus": 5000000, "price": 30000},
    16: {"name": "🌟 Мифический", "multiplier": 100, "energy": 5000, "daily_bonus": 10000000, "price": 40000},
    17: {"name": "👹 Демонический", "multiplier": 150, "energy": 7500, "daily_bonus": 20000000, "price": 50000},
    18: {"name": "😇 Божественный", "multiplier": 200, "energy": 10000, "daily_bonus": 50000000, "price": 75000},
    19: {"name": "🌌 Космический", "multiplier": 300, "energy": 15000, "daily_bonus": 100000000, "price": 100000},
    20: {"name": "🌀 Хаотический", "multiplier": 500, "energy": 25000, "daily_bonus": 250000000, "price": 150000},
    21: {"name": "💀 Бессмертный", "multiplier": 750, "energy": 40000, "daily_bonus": 500000000, "price": 200000},
    22: {"name": "🐉 Драконий", "multiplier": 1000, "energy": 60000, "daily_bonus": 1000000000, "price": 250000},
    23: {"name": "👑 Императорский", "multiplier": 1500, "energy": 80000, "daily_bonus": 2500000000, "price": 300000},
    24: {"name": "∞ Бесконечный", "multiplier": 2500, "energy": 100000, "daily_bonus": 5000000000, "price": 400000},
    25: {"name": "🪐 Творец", "multiplier": 5000, "energy": 150000, "daily_bonus": 10000000000, "price": 500000},
    26: {"name": "🌠 Архитектор", "multiplier": 10000, "energy": 250000, "daily_bonus": 25000000000, "price": 750000},
    27: {"name": "🔥 Абсолют", "multiplier": 25000, "energy": 500000, "daily_bonus": 50000000000, "price": 1000000},
    28: {"name": "💎 Вседержитель", "multiplier": 50000, "energy": 1000000, "daily_bonus": 100000000000, "price": 2500000},
    29: {"name": "👁️ Всевидящий", "multiplier": 100000, "energy": 2500000, "daily_bonus": 250000000000, "price": 5000000},
    30: {"name": "🌀 Создатель", "multiplier": 250000, "energy": 5000000, "daily_bonus": 1000000000000, "price": 10000000},
}

# ============================================================================
# ⛏️ РЕСУРСЫ ШАХТЫ (30 ВИДОВ) - РЕДАКТИРУЕТСЯ ЧЕРЕЗ АДМИНКУ
# ============================================================================

MINE_RESOURCES: Dict[int, Dict[str, Any]] = {
    1: {"name": "🪨 Камень", "min_drop": 10, "max_drop": 50, "exp": 10, "price": 100, "required_level": 1},
    2: {"name": "⚙️ Железо", "min_drop": 8, "max_drop": 30, "exp": 20, "price": 500, "required_level": 2},
    3: {"name": "🥉 Медь", "min_drop": 8, "max_drop": 25, "exp": 25, "price": 800, "required_level": 3},
    4: {"name": "🥈 Серебро", "min_drop": 6, "max_drop": 20, "exp": 30, "price": 1500, "required_level": 5},
    5: {"name": "🥇 Золото", "min_drop": 5, "max_drop": 15, "exp": 40, "price": 5000, "required_level": 7},
    6: {"name": "💎 Алмаз", "min_drop": 4, "max_drop": 12, "exp": 60, "price": 25000, "required_level": 10},
    7: {"name": "🔴 Рубин", "min_drop": 3, "max_drop": 10, "exp": 80, "price": 50000, "required_level": 12},
    8: {"name": "🟢 Изумруд", "min_drop": 3, "max_drop": 10, "exp": 90, "price": 75000, "required_level": 14},
    9: {"name": "🔵 Сапфир", "min_drop": 2, "max_drop": 8, "exp": 100, "price": 100000, "required_level": 16},
    10: {"name": "💜 Аметист", "min_drop": 2, "max_drop": 8, "exp": 110, "price": 150000, "required_level": 18},
    11: {"name": "⚪ Мифрил", "min_drop": 2, "max_drop": 6, "exp": 140, "price": 500000, "required_level": 20},
    12: {"name": "🟡 Адамантий", "min_drop": 2, "max_drop": 5, "exp": 160, "price": 1000000, "required_level": 22},
    13: {"name": "⚫ Оникс", "min_drop": 2, "max_drop": 5, "exp": 180, "price": 2500000, "required_level": 24},
    14: {"name": "🔹 Титан", "min_drop": 1, "max_drop": 4, "exp": 200, "price": 5000000, "required_level": 26},
    15: {"name": "🌀 Обсидиан", "min_drop": 1, "max_drop": 3, "exp": 240, "price": 10000000, "required_level": 28},
    16: {"name": "✨ Мифрил+", "min_drop": 1, "max_drop": 3, "exp": 300, "price": 25000000, "required_level": 30},
    17: {"name": "💠 Орихалк", "min_drop": 1, "max_drop": 2, "exp": 400, "price": 50000000, "required_level": 33},
    18: {"name": "🔥 Вулканит", "min_drop": 1, "max_drop": 2, "exp": 500, "price": 100000000, "required_level": 36},
    19: {"name": "❄️ Криолит", "min_drop": 1, "max_drop": 2, "exp": 600, "price": 250000000, "required_level": 39},
    20: {"name": "💎 Космит", "min_drop": 1, "max_drop": 1, "exp": 1000, "price": 1000000000, "required_level": 42},
    21: {"name": "⭐ Звездный", "min_drop": 1, "max_drop": 1, "exp": 2000, "price": 5000000000, "required_level": 45},
    22: {"name": "🌌 Хаотит", "min_drop": 1, "max_drop": 1, "exp": 5000, "price": 25000000000, "required_level": 48},
    23: {"name": "💀 Некротит", "min_drop": 1, "max_drop": 1, "exp": 10000, "price": 100000000000, "required_level": 51},
    24: {"name": "😇 Святит", "min_drop": 1, "max_drop": 1, "exp": 25000, "price": 500000000000, "required_level": 54},
    25: {"name": "👑 Королит", "min_drop": 1, "max_drop": 1, "exp": 50000, "price": 2500000000000, "required_level": 57},
    26: {"name": "∞ Бесконечность", "min_drop": 1, "max_drop": 1, "exp": 100000, "price": 10000000000000, "required_level": 60},
    27: {"name": "🔥 Абсолютит", "min_drop": 1, "max_drop": 1, "exp": 250000, "price": 50000000000000, "required_level": 63},
    28: {"name": "💎 Создатель", "min_drop": 1, "max_drop": 1, "exp": 500000, "price": 250000000000000, "required_level": 66},
    29: {"name": "👁️ Всевидящий", "min_drop": 1, "max_drop": 1, "exp": 1000000, "price": 1000000000000000, "required_level": 69},
    30: {"name": "🌀 Изначальный", "min_drop": 1, "max_drop": 1, "exp": 5000000, "price": 10000000000000000, "required_level": 72},
}

# ============================================================================
# 💼 ПРОФЕССИИ (60+) - РЕДАКТИРУЕТСЯ ЧЕРЕЗ АДМИНКУ
# ============================================================================

PROFESSIONS: Dict[int, Dict[str, Any]] = {
    # Начальный уровень (1-10)
    1: {"name": "👷‍♂️ Строитель", "min_earn": 10000, "max_earn": 25000, "exp": 100, "cooldown": 300, "req_level": 1, "req_vip": 0},
    2: {"name": "🚕 Таксист", "min_earn": 15000, "max_earn": 35000, "exp": 120, "cooldown": 300, "req_level": 2, "req_vip": 0},
    3: {"name": "⚡ Электрик", "min_earn": 20000, "max_earn": 45000, "exp": 150, "cooldown": 300, "req_level": 3, "req_vip": 0},
    4: {"name": "💻 Программист", "min_earn": 30000, "max_earn": 60000, "exp": 180, "cooldown": 300, "req_level": 4, "req_vip": 0},
    5: {"name": "🏥 Врач", "min_earn": 40000, "max_earn": 80000, "exp": 200, "cooldown": 300, "req_level": 5, "req_vip": 0},
    6: {"name": "👨‍🍳 Повар", "min_earn": 25000, "max_earn": 50000, "exp": 150, "cooldown": 300, "req_level": 3, "req_vip": 0},
    7: {"name": "👨‍🌾 Фермер", "min_earn": 30000, "max_earn": 60000, "exp": 160, "cooldown": 300, "req_level": 4, "req_vip": 0},
    8: {"name": "👮‍♂️ Полицейский", "min_earn": 45000, "max_earn": 90000, "exp": 220, "cooldown": 300, "req_level": 6, "req_vip": 0},
    9: {"name": "👨‍🚒 Пожарный", "min_earn": 50000, "max_earn": 100000, "exp": 250, "cooldown": 300, "req_level": 7, "req_vip": 0},
    10: {"name": "👩‍🏫 Учитель", "min_earn": 35000, "max_earn": 70000, "exp": 180, "cooldown": 300, "req_level": 5, "req_vip": 0},
    
    # Средний уровень (11-30)
    11: {"name": "⛏️ Шахтер", "min_earn": 100000, "max_earn": 200000, "exp": 350, "cooldown": 300, "req_level": 10, "req_vip": 0},
    12: {"name": "🎨 Художник", "min_earn": 150000, "max_earn": 300000, "exp": 400, "cooldown": 300, "req_level": 12, "req_vip": 0},
    13: {"name": "🎤 Певец", "min_earn": 200000, "max_earn": 400000, "exp": 450, "cooldown": 300, "req_level": 14, "req_vip": 0},
    14: {"name": "⚽ Спортсмен", "min_earn": 300000, "max_earn": 600000, "exp": 500, "cooldown": 300, "req_level": 16, "req_vip": 0},
    15: {"name": "🧙‍♂️ Маг", "min_earn": 500000, "max_earn": 1000000, "exp": 600, "cooldown": 300, "req_level": 18, "req_vip": 1},
    16: {"name": "⚔️ Воин", "min_earn": 750000, "max_earn": 1500000, "exp": 700, "cooldown": 300, "req_level": 20, "req_vip": 2},
    17: {"name": "🏹 Лучник", "min_earn": 1000000, "max_earn": 2000000, "exp": 800, "cooldown": 300, "req_level": 22, "req_vip": 3},
    18: {"name": "👨‍🔬 Ученый", "min_earn": 1500000, "max_earn": 3000000, "exp": 900, "cooldown": 300, "req_level": 24, "req_vip": 4},
    19: {"name": "👨‍✈️ Пилот", "min_earn": 2000000, "max_earn": 4000000, "exp": 1000, "cooldown": 300, "req_level": 26, "req_vip": 5},
    20: {"name": "🤵‍♂️ Банкир", "min_earn": 3000000, "max_earn": 6000000, "exp": 1200, "cooldown": 300, "req_level": 28, "req_vip": 6},
    
    # Высокий уровень (31-60)
    21: {"name": "🦸‍♂️ Супергерой", "min_earn": 10000000, "max_earn": 20000000, "exp": 2000, "cooldown": 300, "req_level": 30, "req_vip": 1},
    22: {"name": "🛸 Космонавт", "min_earn": 25000000, "max_earn": 50000000, "exp": 3000, "cooldown": 300, "req_level": 35, "req_vip": 3},
    23: {"name": "🐉 Драконовластелин", "min_earn": 50000000, "max_earn": 100000000, "exp": 5000, "cooldown": 300, "req_level": 40, "req_vip": 5},
    24: {"name": "👑 Император", "min_earn": 100000000, "max_earn": 200000000, "exp": 7500, "cooldown": 300, "req_level": 45, "req_vip": 8},
    25: {"name": "🌌 Повелитель галактик", "min_earn": 250000000, "max_earn": 500000000, "exp": 10000, "cooldown": 300, "req_level": 50, "req_vip": 10},
    26: {"name": "🌀 Властелин хаоса", "min_earn": 500000000, "max_earn": 1000000000, "exp": 15000, "cooldown": 300, "req_level": 55, "req_vip": 12},
    27: {"name": "😇 Архангел", "min_earn": 1000000000, "max_earn": 2000000000, "exp": 25000, "cooldown": 300, "req_level": 60, "req_vip": 15},
    28: {"name": "💀 Жнец душ", "min_earn": 2500000000, "max_earn": 5000000000, "exp": 40000, "cooldown": 300, "req_level": 65, "req_vip": 18},
    29: {"name": "🪐 Творец миров", "min_earn": 5000000000, "max_earn": 10000000000, "exp": 60000, "cooldown": 300, "req_level": 70, "req_vip": 20},
    30: {"name": "∞ Бесконечный", "min_earn": 10000000000, "max_earn": 25000000000, "exp": 100000, "cooldown": 300, "req_level": 75, "req_vip": 25},
}

# Продолжение в следующих частях из-за ограничения размера...
# Полный файл будет содержать все 30 профессий, мечи, боссов, казино и т.д.
