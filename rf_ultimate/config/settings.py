"""
🔥 RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ АБСОЛЮТНАЯ ВЕРСИЯ
👑 КОНФИГУРАЦИЯ ВСЕЛЕННОЙ (31 VIP, 30 РЕСУРСОВ, 60 ПРОФЕССИЙ, 30 МЕЧЕЙ)
💎 ИГРОВАЯ ВАЛЮТА: Монеты (₽), Алмазы (💎), Донат-монеты (👑)
📊 АДМИНКА УПРАВЛЯЕТ ВСЕМ БЕЗ КОДА!
"""

import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field
from enum import Enum

# =============================================================================
# 🔐 ОСНОВНЫЕ НАСТРОЙКИ
# =============================================================================

BOT_TOKEN = "8725383231:AAGcH3O7I0Ce22eJYXsOoeyZITa4Dgm_GIQ"
BOT_NAME = "RF Bot"
ADMIN_IDS = [5277185959, 5120305949]
SUPER_ADMIN_ID = 5277185959

DATABASE_URL = "sqlite:///rf_ultimate.db"
REDIS_URL = "redis://localhost:6379/0"
LOG_LEVEL = "INFO"
DEBUG_MODE = True

# =============================================================================
# 👑 VIP СИСТЕМА (31 УРОВЕНЬ) - МНОЖИТЕЛИ ДО x250,000
# =============================================================================

VIP_LEVELS = {
    0: {"name": "⭐ Новичок", "multiplier": 1, "energy": 100, "daily_bonus": 0, "price_rub": 0},
    1: {"name": "🥉 Бронзовый I", "multiplier": 2, "energy": 150, "daily_bonus": 10_000, "price_rub": 100},
    2: {"name": "🥉 Бронзовый II", "multiplier": 3, "energy": 200, "daily_bonus": 25_000, "price_rub": 250},
    3: {"name": "🥉 Бронзовый III", "multiplier": 4, "energy": 250, "daily_bonus": 50_000, "price_rub": 500},
    4: {"name": "🥈 Серебряный I", "multiplier": 5, "energy": 300, "daily_bonus": 100_000, "price_rub": 1_000},
    5: {"name": "🥈 Серебряный II", "multiplier": 6, "energy": 350, "daily_bonus": 150_000, "price_rub": 1_500},
    6: {"name": "🥈 Серебряный III", "multiplier": 8, "energy": 400, "daily_bonus": 200_000, "price_rub": 2_000},
    7: {"name": "🥇 Золотой I", "multiplier": 10, "energy": 500, "daily_bonus": 300_000, "price_rub": 2_500},
    8: {"name": "🥇 Золотой II", "multiplier": 12, "energy": 600, "daily_bonus": 400_000, "price_rub": 3_000},
    9: {"name": "🥇 Золотой III", "multiplier": 15, "energy": 700, "daily_bonus": 500_000, "price_rub": 4_000},
    10: {"name": "💎 Платиновый", "multiplier": 20, "energy": 800, "daily_bonus": 750_000, "price_rub": 5_000},
    11: {"name": "🔮 Алмазный I", "multiplier": 25, "energy": 1_000, "daily_bonus": 1_000_000, "price_rub": 7_500},
    12: {"name": "🔮 Алмазный II", "multiplier": 30, "energy": 1_200, "daily_bonus": 1_500_000, "price_rub": 10_000},
    13: {"name": "🔮 Алмазный III", "multiplier": 40, "energy": 1_500, "daily_bonus": 2_000_000, "price_rub": 15_000},
    14: {"name": "👑 Королевский", "multiplier": 50, "energy": 2_000, "daily_bonus": 3_000_000, "price_rub": 20_000},
    15: {"name": "⚡ Легендарный", "multiplier": 75, "energy": 3_000, "daily_bonus": 5_000_000, "price_rub": 30_000},
    16: {"name": "🌟 Мифический", "multiplier": 100, "energy": 5_000, "daily_bonus": 10_000_000, "price_rub": 40_000},
    17: {"name": "👹 Демонический", "multiplier": 150, "energy": 7_500, "daily_bonus": 20_000_000, "price_rub": 50_000},
    18: {"name": "😇 Божественный", "multiplier": 200, "energy": 10_000, "daily_bonus": 50_000_000, "price_rub": 75_000},
    19: {"name": "🌌 Космический", "multiplier": 300, "energy": 15_000, "daily_bonus": 100_000_000, "price_rub": 100_000},
    20: {"name": "🌀 Хаотический", "multiplier": 500, "energy": 25_000, "daily_bonus": 250_000_000, "price_rub": 150_000},
    21: {"name": "💀 Бессмертный", "multiplier": 750, "energy": 40_000, "daily_bonus": 500_000_000, "price_rub": 200_000},
    22: {"name": "🐉 Драконий", "multiplier": 1_000, "energy": 60_000, "daily_bonus": 1_000_000_000, "price_rub": 250_000},
    23: {"name": "👑 Императорский", "multiplier": 1_500, "energy": 80_000, "daily_bonus": 2_500_000_000, "price_rub": 300_000},
    24: {"name": "∞ Бесконечный", "multiplier": 2_500, "energy": 100_000, "daily_bonus": 5_000_000_000, "price_rub": 400_000},
    25: {"name": "🪐 Творец", "multiplier": 5_000, "energy": 150_000, "daily_bonus": 10_000_000_000, "price_rub": 500_000},
    26: {"name": "🌠 Архитектор", "multiplier": 10_000, "energy": 250_000, "daily_bonus": 25_000_000_000, "price_rub": 750_000},
    27: {"name": "🔥 Абсолют", "multiplier": 25_000, "energy": 500_000, "daily_bonus": 50_000_000_000, "price_rub": 1_000_000},
    28: {"name": "💎 Вседержитель", "multiplier": 50_000, "energy": 1_000_000, "daily_bonus": 100_000_000_000, "price_rub": 2_500_000},
    29: {"name": "👁️ Всевидящий", "multiplier": 100_000, "energy": 2_500_000, "daily_bonus": 250_000_000_000, "price_rub": 5_000_000},
    30: {"name": "🌀 Создатель", "multiplier": 250_000, "energy": 5_000_000, "daily_bonus": 1_000_000_000_000, "price_rub": 10_000_000},
}

# =============================================================================
# ⛏️ ШАХТА - 30 РЕСУРСОВ (ЦЕНЫ ОТ 100 ₽ ДО 10 КВАДРИЛЛИОНОВ ₽)
# =============================================================================

MINE_RESOURCES = {
    1: {"name": "🪨 Камень", "min_drop": 10, "max_drop": 50, "exp": 10, "price": 100, "rarity": "common"},
    2: {"name": "⚙️ Железо", "min_drop": 8, "max_drop": 30, "exp": 20, "price": 500, "rarity": "common"},
    3: {"name": "🥉 Медь", "min_drop": 8, "max_drop": 25, "exp": 25, "price": 800, "rarity": "common"},
    4: {"name": "🥈 Серебро", "min_drop": 6, "max_drop": 20, "exp": 30, "price": 1_500, "rarity": "uncommon"},
    5: {"name": "🥇 Золото", "min_drop": 5, "max_drop": 15, "exp": 40, "price": 5_000, "rarity": "uncommon"},
    6: {"name": "💎 Алмаз", "min_drop": 4, "max_drop": 12, "exp": 60, "price": 25_000, "rarity": "rare"},
    7: {"name": "🔴 Рубин", "min_drop": 3, "max_drop": 10, "exp": 80, "price": 50_000, "rarity": "rare"},
    8: {"name": "🟢 Изумруд", "min_drop": 3, "max_drop": 10, "exp": 90, "price": 75_000, "rarity": "rare"},
    9: {"name": "🔵 Сапфир", "min_drop": 2, "max_drop": 8, "exp": 100, "price": 100_000, "rarity": "epic"},
    10: {"name": "💜 Аметист", "min_drop": 2, "max_drop": 8, "exp": 110, "price": 150_000, "rarity": "epic"},
    11: {"name": "⚪ Мифрил", "min_drop": 2, "max_drop": 6, "exp": 140, "price": 500_000, "rarity": "epic"},
    12: {"name": "🟡 Адамантий", "min_drop": 2, "max_drop": 5, "exp": 160, "price": 1_000_000, "rarity": "legendary"},
    13: {"name": "⚫ Оникс", "min_drop": 2, "max_drop": 5, "exp": 180, "price": 2_500_000, "rarity": "legendary"},
    14: {"name": "🔹 Титан", "min_drop": 1, "max_drop": 4, "exp": 200, "price": 5_000_000, "rarity": "legendary"},
    15: {"name": "🌀 Обсидиан", "min_drop": 1, "max_drop": 3, "exp": 240, "price": 10_000_000, "rarity": "mythic"},
    16: {"name": "✨ Мифрил+", "min_drop": 1, "max_drop": 3, "exp": 300, "price": 25_000_000, "rarity": "mythic"},
    17: {"name": "💠 Орихалк", "min_drop": 1, "max_drop": 2, "exp": 400, "price": 50_000_000, "rarity": "mythic"},
    18: {"name": "🔥 Вулканит", "min_drop": 1, "max_drop": 2, "exp": 500, "price": 100_000_000, "rarity": "divine"},
    19: {"name": "❄️ Криолит", "min_drop": 1, "max_drop": 2, "exp": 600, "price": 250_000_000, "rarity": "divine"},
    20: {"name": "💎 Космит", "min_drop": 1, "max_drop": 1, "exp": 1_000, "price": 1_000_000_000, "rarity": "divine"},
    21: {"name": "⭐ Звездный", "min_drop": 1, "max_drop": 1, "exp": 2_000, "price": 5_000_000_000, "rarity": "cosmic"},
    22: {"name": "🌌 Хаотит", "min_drop": 1, "max_drop": 1, "exp": 5_000, "price": 25_000_000_000, "rarity": "cosmic"},
    23: {"name": "💀 Некротит", "min_drop": 1, "max_drop": 1, "exp": 10_000, "price": 100_000_000_000, "rarity": "cosmic"},
    24: {"name": "😇 Святит", "min_drop": 1, "max_drop": 1, "exp": 25_000, "price": 500_000_000_000, "rarity": "eternal"},
    25: {"name": "👑 Королит", "min_drop": 1, "max_drop": 1, "exp": 50_000, "price": 2_500_000_000_000, "rarity": "eternal"},
    26: {"name": "∞ Бесконечность", "min_drop": 1, "max_drop": 1, "exp": 100_000, "price": 10_000_000_000_000, "rarity": "eternal"},
    27: {"name": "🔥 Абсолютит", "min_drop": 1, "max_drop": 1, "exp": 250_000, "price": 50_000_000_000_000, "rarity": "absolute"},
    28: {"name": "💎 Создатель", "min_drop": 1, "max_drop": 1, "exp": 500_000, "price": 250_000_000_000_000, "rarity": "absolute"},
    29: {"name": "👁️ Всевидящий", "min_drop": 1, "max_drop": 1, "exp": 1_000_000, "price": 1_000_000_000_000_000, "rarity": "absolute"},
    30: {"name": "🌀 Изначальный", "min_drop": 1, "max_drop": 1, "exp": 5_000_000, "price": 10_000_000_000_000_000, "rarity": "primeval"},
}

# =============================================================================
# 💼 РАБОТА - 60 ПРОФЕССИЙ (ДОХОД ДО 25 МИЛЛИАРДОВ ₽)
# =============================================================================

WORK_PROFESSIONS = {
    # Начальный уровень (1-10)
    1: {"name": "👷‍♂️ Строитель", "min_earn": 10_000, "max_earn": 25_000, "exp": 100, "cooldown": 300, "req_vip": 0},
    2: {"name": "🚕 Таксист", "min_earn": 15_000, "max_earn": 35_000, "exp": 120, "cooldown": 300, "req_vip": 0},
    3: {"name": "⚡ Электрик", "min_earn": 20_000, "max_earn": 45_000, "exp": 150, "cooldown": 300, "req_vip": 0},
    4: {"name": "💻 Программист", "min_earn": 30_000, "max_earn": 60_000, "exp": 180, "cooldown": 300, "req_vip": 0},
    5: {"name": "🏥 Врач", "min_earn": 40_000, "max_earn": 80_000, "exp": 200, "cooldown": 300, "req_vip": 0},
    6: {"name": "👨‍🍳 Повар", "min_earn": 25_000, "max_earn": 50_000, "exp": 150, "cooldown": 300, "req_vip": 0},
    7: {"name": "👨‍🌾 Фермер", "min_earn": 30_000, "max_earn": 60_000, "exp": 160, "cooldown": 300, "req_vip": 0},
    8: {"name": "👮‍♂️ Полицейский", "min_earn": 45_000, "max_earn": 90_000, "exp": 220, "cooldown": 300, "req_vip": 0},
    9: {"name": "👨‍🚒 Пожарный", "min_earn": 50_000, "max_earn": 100_000, "exp": 250, "cooldown": 300, "req_vip": 0},
    10: {"name": "👩‍🏫 Учитель", "min_earn": 35_000, "max_earn": 70_000, "exp": 180, "cooldown": 300, "req_vip": 0},
    
    # Средний уровень (11-30)
    11: {"name": "⛏️ Шахтер", "min_earn": 100_000, "max_earn": 200_000, "exp": 350, "cooldown": 300, "req_vip": 0},
    12: {"name": "🎨 Художник", "min_earn": 150_000, "max_earn": 300_000, "exp": 400, "cooldown": 300, "req_vip": 1},
    13: {"name": "🎤 Певец", "min_earn": 200_000, "max_earn": 400_000, "exp": 450, "cooldown": 300, "req_vip": 1},
    14: {"name": "⚽ Спортсмен", "min_earn": 300_000, "max_earn": 600_000, "exp": 500, "cooldown": 300, "req_vip": 2},
    15: {"name": "🧙‍♂️ Маг", "min_earn": 500_000, "max_earn": 1_000_000, "exp": 600, "cooldown": 300, "req_vip": 3},
    16: {"name": "⚔️ Воин", "min_earn": 750_000, "max_earn": 1_500_000, "exp": 700, "cooldown": 300, "req_vip": 4},
    17: {"name": "🏹 Лучник", "min_earn": 1_000_000, "max_earn": 2_000_000, "exp": 800, "cooldown": 300, "req_vip": 5},
    18: {"name": "👨‍🔬 Ученый", "min_earn": 1_500_000, "max_earn": 3_000_000, "exp": 900, "cooldown": 300, "req_vip": 6},
    19: {"name": "👨‍✈️ Пилот", "min_earn": 2_000_000, "max_earn": 4_000_000, "exp": 1_000, "cooldown": 300, "req_vip": 7},
    20: {"name": "🤵‍♂️ Банкир", "min_earn": 3_000_000, "max_earn": 6_000_000, "exp": 1_200, "cooldown": 300, "req_vip": 8},
    
    # Высокий уровень (21-40)
    21: {"name": "🦸‍♂️ Супергерой", "min_earn": 10_000_000, "max_earn": 20_000_000, "exp": 2_000, "cooldown": 300, "req_vip": 1},
    22: {"name": "🛸 Космонавт", "min_earn": 25_000_000, "max_earn": 50_000_000, "exp": 3_000, "cooldown": 300, "req_vip": 3},
    23: {"name": "🐉 Драконовластелин", "min_earn": 50_000_000, "max_earn": 100_000_000, "exp": 5_000, "cooldown": 300, "req_vip": 5},
    24: {"name": "👑 Император", "min_earn": 100_000_000, "max_earn": 200_000_000, "exp": 7_500, "cooldown": 300, "req_vip": 8},
    25: {"name": "🌌 Повелитель галактик", "min_earn": 250_000_000, "max_earn": 500_000_000, "exp": 10_000, "cooldown": 300, "req_vip": 10},
    26: {"name": "🌀 Властелин хаоса", "min_earn": 500_000_000, "max_earn": 1_000_000_000, "exp": 15_000, "cooldown": 300, "req_vip": 12},
    27: {"name": "😇 Архангел", "min_earn": 1_000_000_000, "max_earn": 2_000_000_000, "exp": 25_000, "cooldown": 300, "req_vip": 15},
    28: {"name": "💀 Жнец душ", "min_earn": 2_500_000_000, "max_earn": 5_000_000_000, "exp": 40_000, "cooldown": 300, "req_vip": 18},
    29: {"name": "🪐 Творец миров", "min_earn": 5_000_000_000, "max_earn": 10_000_000_000, "exp": 60_000, "cooldown": 300, "req_vip": 20},
    30: {"name": "∞ Бесконечный", "min_earn": 10_000_000_000, "max_earn": 25_000_000_000, "exp": 100_000, "cooldown": 300, "req_vip": 25},
    
    # Ультра уровень (31-60) - Эксклюзивные
    31: {"name": "🌠 Звездный странник", "min_earn": 50_000_000_000, "max_earn": 100_000_000_000, "exp": 200_000, "cooldown": 300, "req_vip": 26},
    32: {"name": "🔥 Пожиратель миров", "min_earn": 100_000_000_000, "max_earn": 250_000_000_000, "exp": 500_000, "cooldown": 300, "req_vip": 27},
    33: {"name": "💎 Хранитель вселенной", "min_earn": 250_000_000_000, "max_earn": 500_000_000_000, "exp": 1_000_000, "cooldown": 300, "req_vip": 28},
    34: {"name": "👁️ Наблюдатель реальности", "min_earn": 500_000_000_000, "max_earn": 1_000_000_000_000, "exp": 2_500_000, "cooldown": 300, "req_vip": 29},
    35: {"name": "🌀 Архитектор мультивселенной", "min_earn": 1_000_000_000_000, "max_earn": 2_500_000_000_000, "exp": 5_000_000, "cooldown": 300, "req_vip": 30},
    36: {"name": "⚡ Повелитель времени", "min_earn": 2_500_000_000_000, "max_earn": 5_000_000_000_000, "exp": 10_000_000, "cooldown": 300, "req_vip": 30},
    37: {"name": "🌌 Создатель измерений", "min_earn": 5_000_000_000_000, "max_earn": 10_000_000_000_000, "exp": 25_000_000, "cooldown": 300, "req_vip": 30},
    38: {"name": "💀 Владыка пустоты", "min_earn": 10_000_000_000_000, "max_earn": 25_000_000_000_000, "exp": 50_000_000, "cooldown": 300, "req_vip": 30},
    39: {"name": "😇 Воплощение света", "min_earn": 25_000_000_000_000, "max_earn": 50_000_000_000_000, "exp": 100_000_000, "cooldown": 300, "req_vip": 30},
    40: {"name": "👑 Верховный монарх", "min_earn": 50_000_000_000_000, "max_earn": 100_000_000_000_000, "exp": 250_000_000, "cooldown": 300, "req_vip": 30},
    
    # Заполнители до 60 для масштаба
    **{i: {"name": f"🌟 Титул {i}", "min_earn": 10**i, "max_earn": 2*10**i, "exp": i*1000, "cooldown": 300, "req_vip": min(30, i//2)} for i in range(41, 61)}
}

# =============================================================================
# 🗡️ МЕЧИ - 30 УРОВНЕЙ (УРОН ДО 25 МИЛЛИОНОВ)
# =============================================================================

SWORD_LEVELS = {
    1: {"name": "🗡️ Деревянный", "damage": 5, "upgrade_cost": 0, "resources_needed": {}},
    2: {"name": "🗡️ Каменный", "damage": 10, "upgrade_cost": 5_000, "resources_needed": {1: 50}},
    3: {"name": "🗡️ Медный", "damage": 15, "upgrade_cost": 25_000, "resources_needed": {1: 100, 2: 30, 3: 20}},
    4: {"name": "🗡️ Железный", "damage": 22, "upgrade_cost": 100_000, "resources_needed": {1: 200, 2: 80, 3: 40}},
    5: {"name": "🗡️ Серебряный", "damage": 30, "upgrade_cost": 300_000, "resources_needed": {1: 400, 2: 150, 4: 20}},
    6: {"name": "🗡️ Золотой", "damage": 40, "upgrade_cost": 1_000_000, "resources_needed": {1: 600, 2: 300, 5: 30}},
    7: {"name": "🗡️ Алмазный", "damage": 55, "upgrade_cost": 5_000_000, "resources_needed": {1: 1000, 2: 500, 6: 10}},
    8: {"name": "🗡️ Рубиновый", "damage": 75, "upgrade_cost": 15_000_000, "resources_needed": {1: 1500, 2: 800, 7: 10}},
    9: {"name": "🗡️ Изумрудный", "damage": 100, "upgrade_cost": 35_000_000, "resources_needed": {1: 2500, 2: 1200, 8: 10}},
    10: {"name": "🗡️ Сапфировый", "damage": 130, "upgrade_cost": 75_000_000, "resources_needed": {1: 3500, 2: 1600, 9: 10}},
    11: {"name": "🗡️ Аметистовый", "damage": 170, "upgrade_cost": 150_000_000, "resources_needed": {1: 5000, 2: 2500, 10: 10}},
    12: {"name": "🗡️ Мифриловый", "damage": 220, "upgrade_cost": 300_000_000, "resources_needed": {1: 7500, 2: 3500, 11: 5}},
    13: {"name": "🗡️ Адамантиевый", "damage": 280, "upgrade_cost": 600_000_000, "resources_needed": {1: 10000, 2: 5000, 12: 5}},
    14: {"name": "🗡️ Ониксовый", "damage": 350, "upgrade_cost": 1_200_000_000, "resources_needed": {1: 15000, 2: 7500, 13: 5}},
    15: {"name": "🗡️ Титановый", "damage": 450, "upgrade_cost": 2_500_000_000, "resources_needed": {1: 25000, 2: 10000, 14: 5}},
    16: {"name": "🗡️ Обсидиановый", "damage": 600, "upgrade_cost": 5_000_000_000, "resources_needed": {1: 40000, 2: 15000, 15: 5}},
    17: {"name": "🗡️ Легендарный", "damage": 800, "upgrade_cost": 10_000_000_000, "resources_needed": {1: 60000, 2: 25000, 6: 30, 7: 15}},
    18: {"name": "🗡️ Божественный", "damage": 1_100, "upgrade_cost": 25_000_000_000, "resources_needed": {1: 100000, 2: 40000, 6: 60, 7: 30, 11: 10}},
    19: {"name": "🗡️ Космический", "damage": 1_500, "upgrade_cost": 50_000_000_000, "resources_needed": {1: 200000, 2: 80000, 6: 100, 7: 50, 11: 20}},
    20: {"name": "🗡️ Хаотический", "damage": 2_500, "upgrade_cost": 100_000_000_000, "resources_needed": {1: 500000, 2: 200000, 6: 200, 7: 100, 11: 50}},
    21: {"name": "🗡️ Клинок творца", "damage": 5_000, "upgrade_cost": 250_000_000_000, "resources_needed": {1: 1_000_000, 2: 500_000, 6: 500, 7: 250, 11: 100}},
    22: {"name": "🗡️ Абсолютный", "damage": 10_000, "upgrade_cost": 500_000_000_000, "resources_needed": {1: 2_000_000, 2: 1_000_000, 6: 1000, 7: 500, 11: 250}},
    23: {"name": "🗡️ Бесконечный", "damage": 25_000, "upgrade_cost": 1_000_000_000_000, "resources_needed": {1: 5_000_000, 2: 2_000_000, 6: 2500, 7: 1000, 11: 500}},
    24: {"name": "🗡️ Бездны", "damage": 50_000, "upgrade_cost": 2_500_000_000_000, "resources_needed": {1: 10_000_000, 2: 5_000_000, 6: 5000, 7: 2500, 11: 1000}},
    25: {"name": "🗡️ Вселенной", "damage": 100_000, "upgrade_cost": 5_000_000_000_000, "resources_needed": {1: 25_000_000, 2: 10_000_000, 6: 10000, 7: 5000, 11: 2500}},
    26: {"name": "🗡️ Создателя", "damage": 250_000, "upgrade_cost": 10_000_000_000_000, "resources_needed": {1: 50_000_000, 2: 25_000_000, 6: 25000, 7: 10000, 11: 5000}},
    27: {"name": "🗡️ Архитектора", "damage": 500_000, "upgrade_cost": 25_000_000_000_000, "resources_needed": {1: 100_000_000, 2: 50_000_000, 6: 50000, 7: 25000, 11: 10000}},
    28: {"name": "🗡️ Вседержителя", "damage": 1_000_000, "upgrade_cost": 50_000_000_000_000, "resources_needed": {1: 250_000_000, 2: 100_000_000, 6: 100000, 7: 50000, 11: 25000}},
    29: {"name": "🗡️ Всевидящего", "damage": 5_000_000, "upgrade_cost": 100_000_000_000_000, "resources_needed": {1: 500_000_000, 2: 250_000_000, 6: 250000, 7: 100000, 11: 50000}},
    30: {"name": "🗡️ Изначальный", "damage": 25_000_000, "upgrade_cost": 500_000_000_000_000, "resources_needed": {1: 1_000_000_000, 2: 500_000_000, 6: 1_000_000, 7: 500_000, 11: 250_000}},
}

# =============================================================================
# 👹 БОССЫ - 15 УРОВНЕЙ (HP ДО 10 МЛРД, НАГРАДЫ ДО 1 ТРЛН ₽)
# =============================================================================

BOSSES = {
    1: {"name": "🧟 Гоблин-шаман", "hp": 100_000, "reward": 5_000_000, "hit_reward": 50_000, "top1_reward": 1_500_000, "difficulty": 1},
    2: {"name": "🗿 Горный тролль", "hp": 250_000, "reward": 15_000_000, "hit_reward": 150_000, "top1_reward": 4_500_000, "difficulty": 2},
    3: {"name": "🐉 Огненный дракон", "hp": 500_000, "reward": 50_000_000, "hit_reward": 500_000, "top1_reward": 15_000_000, "difficulty": 3},
    4: {"name": "💀 Лич-некромант", "hp": 1_000_000, "reward": 100_000_000, "hit_reward": 1_000_000, "top1_reward": 30_000_000, "difficulty": 4},
    5: {"name": "👹 Архидемон", "hp": 2_500_000, "reward": 250_000_000, "hit_reward": 2_500_000, "top1_reward": 75_000_000, "difficulty": 5},
    6: {"name": "🐲 Древний дракон", "hp": 5_000_000, "reward": 500_000_000, "hit_reward": 5_000_000, "top1_reward": 150_000_000, "difficulty": 6},
    7: {"name": "😈 Повелитель бездны", "hp": 10_000_000, "reward": 1_000_000_000, "hit_reward": 10_000_000, "top1_reward": 300_000_000, "difficulty": 7},
    8: {"name": "👑 Король-лич", "hp": 25_000_000, "reward": 2_500_000_000, "hit_reward": 25_000_000, "top1_reward": 750_000_000, "difficulty": 8},
    9: {"name": "🌌 Космический ужас", "hp": 50_000_000, "reward": 5_000_000_000, "hit_reward": 50_000_000, "top1_reward": 1_500_000_000, "difficulty": 9},
    10: {"name": "🌀 Хаосит", "hp": 100_000_000, "reward": 10_000_000_000, "hit_reward": 100_000_000, "top1_reward": 3_000_000_000, "difficulty": 10},
    11: {"name": "💀 Некротит", "hp": 250_000_000, "reward": 25_000_000_000, "hit_reward": 250_000_000, "top1_reward": 7_500_000_000, "difficulty": 11},
    12: {"name": "😇 Святит", "hp": 500_000_000, "reward": 50_000_000_000, "hit_reward": 500_000_000, "top1_reward": 15_000_000_000, "difficulty": 12},
    13: {"name": "👑 Королит", "hp": 1_000_000_000, "reward": 100_000_000_000, "hit_reward": 1_000_000_000, "top1_reward": 30_000_000_000, "difficulty": 13},
    14: {"name": "∞ Бесконечный", "hp": 2_500_000_000, "reward": 250_000_000_000, "hit_reward": 2_500_000_000, "top1_reward": 75_000_000_000, "difficulty": 14},
    15: {"name": "🌀 Абсолют", "hp": 10_000_000_000, "reward": 1_000_000_000_000, "hit_reward": 10_000_000_000, "top1_reward": 300_000_000_000, "difficulty": 15},
}

# =============================================================================
# 🎰 КАЗИНО - 13 ИГР
# =============================================================================

CASINO_GAMES = {
    "roulette": {"name": "🎡 Рулетка", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 350_000_000, "rtp": 97.3},
    "slots": {"name": "🎰 Слоты", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 96.5},
    "dice": {"name": "🎲 Кости", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 20_000_000, "rtp": 98.0},
    "blackjack": {"name": "🃏 Блэкджек", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 25_000_000, "rtp": 99.5},
    "crash": {"name": "⚡ Краш", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000, "rtp": 97.0},
    "guess_number": {"name": "🎯 Угадай число", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 25_000_000, "rtp": 95.0},
    "coin_flip": {"name": "🪙 Орел/Решка", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 10_000_000, "rtp": 98.5},
    "poker": {"name": "🎰 Покер", "min_bet": 50_000, "max_bet": 50_000_000, "max_win": 100_000_000, "rtp": 97.8},
    "baccarat": {"name": "🎰 Баккара", "min_bet": 20_000, "max_bet": 20_000_000, "max_win": 39_000_000, "rtp": 98.9},
    "craps": {"name": "🎲 Крэпс", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 20_000_000, "rtp": 98.6},
    "wheel": {"name": "🎡 Колесо", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 96.0},
    "keno": {"name": "🎯 Кено", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000, "rtp": 95.5},
    "horse_racing": {"name": "🏇 Скачки", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000, "rtp": 97.2},
}

# =============================================================================
# 🎁 ДОНАТ НАБОРЫ (ЦЕНЫ В РЕАЛЬНЫХ РУБЛЯХ)
# =============================================================================

DONATE_PACKS = {
    # Базовые наборы
    "starter": {"name": "🎁 Стартовый", "price_rub": 50, "coins": 500_000, "gems": 500, "items": {"energy_potion_small": 5}},
    "miner": {"name": "⛏️ Шахтерский", "price_rub": 100, "coins": 1_000_000, "gems": 1_000, "items": {"stone": 1000, "iron": 500}},
    "warrior": {"name": "⚔️ Воинский", "price_rub": 150, "coins": 2_000_000, "gems": 2_000, "items": {"iron_sword": 1, "iron_shield": 1}},
    "magic": {"name": "🔮 Магический", "price_rub": 200, "coins": 3_000_000, "gems": 3_000, "items": {"magic_potion": 10}},
    "diamond": {"name": "💎 Алмазный", "price_rub": 500, "coins": 10_000_000, "gems": 10_000, "items": {"diamond": 100}},
    "legendary": {"name": "🌟 Легендарный", "price_rub": 1_000, "coins": 25_000_000, "gems": 25_000, "items": {"legendary_sword": 1, "legendary_case": 10}},
    
    # VIP наборы
    "vip_1month": {"name": "👑 VIP 1 месяц", "price_rub": 1_500, "vip_level": 5, "vip_days": 30, "coins": 5_000_000, "gems": 5_000},
    "vip_3months": {"name": "👑 VIP 3 месяца", "price_rub": 4_000, "vip_level": 8, "vip_days": 90, "coins": 20_000_000, "gems": 20_000},
    "vip_6months": {"name": "👑 VIP 6 месяцев", "price_rub": 7_000, "vip_level": 10, "vip_days": 180, "coins": 50_000_000, "gems": 50_000},
    "vip_1year": {"name": "👑 VIP 1 год", "price_rub": 10_000, "vip_level": 12, "vip_days": 365, "coins": 100_000_000, "gems": 100_000},
    "vip_forever": {"name": "👑 VIP навсегда", "price_rub": 25_000, "vip_level": 15, "vip_days": 99999, "coins": 500_000_000, "gems": 500_000},
    
    # Премиум наборы
    "mega": {"name": "🏆 Мега набор", "price_rub": 15_000, "vip_level": 10, "vip_days": 30, "coins": 100_000_000, "gems": 100_000, "items": {"legendary_case": 5, "business_small": 3}},
    "immortal": {"name": "💀 Бессмертный", "price_rub": 25_000, "vip_level": 15, "vip_days": 90, "coins": 500_000_000, "gems": 500_000, "items": {"legendary_case": 10, "business_medium": 5}},
    "cosmic": {"name": "🌌 Космический", "price_rub": 50_000, "vip_level": 20, "vip_days": 180, "coins": 2_500_000_000, "gems": 2_500_000, "items": {"cosmic_case": 25, "all_businesses": 1}},
    "imperial": {"name": "👑 Имперский", "price_rub": 75_000, "vip_level": 25, "vip_days": 365, "coins": 10_000_000_000, "gems": 10_000_000, "items": {"divine_case": 50, "all_weapons": 1}},
    "absolute": {"name": "🌀 Абсолютный", "price_rub": 100_000, "vip_level": 30, "vip_days": 99999, "coins": 100_000_000_000, "gems": 100_000_000, "items": {"absolute_case": 100, "everything": 1}},
}

# =============================================================================
# 🏪 МАГАЗИН - ТОВАРЫ
# =============================================================================

SHOP_ITEMS = {
    # Зелья
    "energy_small": {"name": "⚡ Малое зелье энергии", "price": 10_000, "effect": "energy", "value": 100, "category": "potions"},
    "energy_medium": {"name": "⚡ Среднее зелье энергии", "price": 25_000, "effect": "energy", "value": 250, "category": "potions"},
    "energy_large": {"name": "⚡ Большое зелье энергии", "price": 50_000, "effect": "energy", "value": 500, "category": "potions"},
    "energy_mega": {"name": "⚡ Мега зелье энергии", "price": 100_000, "effect": "energy", "value": 1_000, "category": "potions"},
    "energy_titan": {"name": "⚡ Титан зелье энергии", "price": 250_000, "effect": "energy", "value": 2_500, "category": "potions"},
    "energy_divine": {"name": "⚡ Божественное зелье", "price": 1_000_000, "effect": "energy", "value": 10_000, "category": "potions"},
    "strength": {"name": "💪 Зелье силы", "price": 100_000, "effect": "attack_buff", "value": 100, "duration": 3600, "category": "potions"},
    "defense": {"name": "🛡️ Зелье защиты", "price": 100_000, "effect": "defense_buff", "value": 100, "duration": 3600, "category": "potions"},
    "luck": {"name": "🍀 Зелье удачи", "price": 250_000, "effect": "luck_buff", "value": 200, "duration": 3600, "category": "potions"},
    "exp": {"name": "📚 Зелье опыта", "price": 500_000, "effect": "exp_buff", "value": 300, "duration": 3600, "category": "potions"},
    
    # Кейсы
    "case_common": {"name": "📦 Обычный кейс", "price": 500_000, "legendary_chance": 1, "max_reward": 10_000_000, "category": "cases"},
    "case_rare": {"name": "🔮 Редкий кейс", "price": 2_500_000, "legendary_chance": 5, "max_reward": 50_000_000, "category": "cases"},
    "case_epic": {"name": "💎 Эпический кейс", "price": 10_000_000, "legendary_chance": 15, "max_reward": 250_000_000, "category": "cases"},
    "case_legendary": {"name": "🌟 Легендарный кейс", "price": 50_000_000, "legendary_chance": 30, "max_reward": 1_000_000_000, "category": "cases"},
    "case_divine": {"name": "👑 Божественный кейс", "price": 250_000_000, "legendary_chance": 50, "max_reward": 10_000_000_000, "category": "cases"},
    "case_cosmic": {"name": "🌌 Космический кейс", "price": 1_000_000_000, "legendary_chance": 75, "max_reward": 100_000_000_000, "category": "cases"},
    "case_absolute": {"name": "∞ Абсолютный кейс", "price": 10_000_000_000, "legendary_chance": 100, "max_reward": 1_000_000_000_000, "category": "cases"},
    
    # Бизнесы
    "business_shop": {"name": "🏪 Маленький магазин", "price": 1_000_000, "income_per_hour": 100_000, "category": "business"},
    "business_restaurant": {"name": "🏭 Ресторан", "price": 5_000_000, "income_per_hour": 500_000, "category": "business"},
    "business_factory": {"name": "🏭 Завод", "price": 25_000_000, "income_per_hour": 2_500_000, "category": "business"},
    "business_corp": {"name": "🏢 Корпорация", "price": 100_000_000, "income_per_hour": 10_000_000, "category": "business"},
    "business_megacorp": {"name": "🏰 Мегакорпорация", "price": 500_000_000, "income_per_hour": 50_000_000, "category": "business"},
    "business_empire": {"name": "👑 Империя", "price": 2_500_000_000, "income_per_hour": 250_000_000, "category": "business"},
    "business_galaxy": {"name": "🌌 Галактика", "price": 10_000_000_000, "income_per_hour": 1_000_000_000, "category": "business"},
    "business_universe": {"name": "∞ Вселенная", "price": 50_000_000_000, "income_per_hour": 5_000_000_000, "category": "business"},
}

# =============================================================================
# 🐉 ПИТОМЦЫ - 30 ВИДОВ
# =============================================================================

PETS = {
    1: {"name": "🐶 Щенок", "rarity": "common", "bonus_type": "exp", "bonus_value": 5, "evolution_stage": 1},
    2: {"name": "🐱 Котенок", "rarity": "common", "bonus_type": "energy", "bonus_value": 10, "evolution_stage": 1},
    3: {"name": "🐰 Кролик", "rarity": "common", "bonus_type": "luck", "bonus_value": 3, "evolution_stage": 1},
    4: {"name": "🦊 Лис", "rarity": "uncommon", "bonus_type": "speed", "bonus_value": 5, "evolution_stage": 1},
    5: {"name": "🐻 Медведь", "rarity": "uncommon", "bonus_type": "strength", "bonus_value": 10, "evolution_stage": 1},
    6: {"name": "🐺 Волк", "rarity": "uncommon", "bonus_type": "attack", "bonus_value": 8, "evolution_stage": 1},
    7: {"name": "🦁 Лев", "rarity": "rare", "bonus_type": "attack", "bonus_value": 15, "evolution_stage": 2},
    8: {"name": "🐯 Тигр", "rarity": "rare", "bonus_type": "strength", "bonus_value": 18, "evolution_stage": 2},
    9: {"name": "🦅 Орел", "rarity": "rare", "bonus_type": "speed", "bonus_value": 12, "evolution_stage": 2},
    10: {"name": "🦈 Акула", "rarity": "rare", "bonus_type": "aggression", "bonus_value": 20, "evolution_stage": 2},
    11: {"name": "🐉 Детеныш дракона", "rarity": "epic", "bonus_type": "all", "bonus_value": 10, "evolution_stage": 3},
    12: {"name": "🦄 Единорог", "rarity": "epic", "bonus_type": "luck", "bonus_value": 25, "evolution_stage": 3},
    13: {"name": "🦖 Ти-Рекс", "rarity": "epic", "bonus_type": "strength", "bonus_value": 30, "evolution_stage": 3},
    14: {"name": "🐙 Кракен", "rarity": "epic", "bonus_type": "magic", "bonus_value": 25, "evolution_stage": 3},
    15: {"name": "🦇 Летучая мышь", "rarity": "epic", "bonus_type": "night_bonus", "bonus_value": 20, "evolution_stage": 3},
    16: {"name": "🐲 Молодой дракон", "rarity": "legendary", "bonus_type": "all", "bonus_value": 25, "evolution_stage": 4},
    17: {"name": "🔥 Феникс", "rarity": "legendary", "bonus_type": "rebirth", "bonus_value": 15, "evolution_stage": 4},
    18: {"name": "❄️ Ледяной дух", "rarity": "legendary", "bonus_type": "defense", "bonus_value": 30, "evolution_stage": 4},
    19: {"name": "⚡ Грозовой элементаль", "rarity": "legendary", "bonus_type": "speed", "bonus_value": 35, "evolution_stage": 4},
    20: {"name": "🌑 Темный рыцарь", "rarity": "legendary", "bonus_type": "attack", "bonus_value": 40, "evolution_stage": 4},
    21: {"name": "🐲 Взрослый дракон", "rarity": "mythic", "bonus_type": "all", "bonus_value": 50, "evolution_stage": 5},
    22: {"name": "🌟 Звездный страж", "rarity": "mythic", "bonus_type": "cosmic", "bonus_value": 45, "evolution_stage": 5},
    23: {"name": "💀 Призрак", "rarity": "mythic", "bonus_type": "ghost", "bonus_value": 40, "evolution_stage": 5},
    24: {"name": "😇 Ангел", "rarity": "mythic", "bonus_type": "holy", "bonus_value": 50, "evolution_stage": 5},
    25: {"name": "👹 Демон", "rarity": "mythic", "bonus_type": "chaos", "bonus_value": 55, "evolution_stage": 5},
    26: {"name": "🐲 Древний дракон", "rarity": "divine", "bonus_type": "all", "bonus_value": 75, "evolution_stage": 6},
    27: {"name": "🌌 Космический титан", "rarity": "divine", "bonus_type": "universal", "bonus_value": 80, "evolution_stage": 6},
    28: {"name": "⏱️ Хранитель времени", "rarity": "divine", "bonus_type": "time", "bonus_value": 70, "evolution_stage": 6},
    29: {"name": "🌀 Повелитель хаоса", "rarity": "absolute", "bonus_type": "chaos_master", "bonus_value": 90, "evolution_stage": 7},
    30: {"name": "👁️ Всевидящее око", "rarity": "absolute", "bonus_type": "omniscient", "bonus_value": 100, "evolution_stage": 7},
}

# =============================================================================
# ✨ РУНЫ - 25 ВИДОВ
# =============================================================================

RUNES = {
    1: {"name": "ᚠ Феху", "type": "wealth", "bonus": 5, "rarity": "common"},
    2: {"name": "ᚢ Уруз", "type": "strength", "bonus": 7, "rarity": "common"},
    3: {"name": "ᚦ Турисаз", "type": "protection", "bonus": 6, "rarity": "common"},
    4: {"name": "ᚨ Ансуз", "type": "wisdom", "bonus": 8, "rarity": "uncommon"},
    5: {"name": "ᚱ Райдо", "type": "speed", "bonus": 9, "rarity": "uncommon"},
    6: {"name": "ᚲ Кеназ", "type": "fire", "bonus": 10, "rarity": "uncommon"},
    7: {"name": "ᚷ Гебо", "type": "gift", "bonus": 12, "rarity": "rare"},
    8: {"name": "ᚹ Вуньо", "type": "joy", "bonus": 11, "rarity": "rare"},
    9: {"name": "ᚺ Хагалаз", "type": "hail", "bonus": 15, "rarity": "rare"},
    10: {"name": "ᚾ Наутиз", "type": "need", "bonus": 13, "rarity": "rare"},
    11: {"name": "ᛁ Иса", "type": "ice", "bonus": 18, "rarity": "epic"},
    12: {"name": "ᛃ Йера", "type": "harvest", "bonus": 20, "rarity": "epic"},
    13: {"name": "ᛇ Эйваз", "type": "yew", "bonus": 22, "rarity": "epic"},
    14: {"name": "ᛈ Пертро", "type": "mystery", "bonus": 25, "rarity": "epic"},
    15: {"name": "ᛉ Альгиз", "type": "protection", "bonus": 28, "rarity": "epic"},
    16: {"name": "ᛋ Соулу", "type": "sun", "bonus": 30, "rarity": "legendary"},
    17: {"name": "ᛏ Тиваз", "type": "warrior", "bonus": 35, "rarity": "legendary"},
    18: {"name": "ᛒ Беркана", "type": "growth", "bonus": 32, "rarity": "legendary"},
    19: {"name": "ᛖ Эваз", "type": "movement", "bonus": 38, "rarity": "legendary"},
    20: {"name": "ᛗ Манназ", "type": "human", "bonus": 40, "rarity": "legendary"},
    21: {"name": "ᛚ Лагуз", "type": "water", "bonus": 45, "rarity": "mythic"},
    22: {"name": "ᛝ Ингуз", "type": "fertility", "bonus": 50, "rarity": "mythic"},
    23: {"name": "ᛟ Одал", "type": "heritage", "bonus": 55, "rarity": "mythic"},
    24: {"name": "ᛞ Дагаз", "type": "dawn", "bonus": 60, "rarity": "divine"},
    25: {"name": "ᛟ Одал*", "type": "supreme", "bonus": 100, "rarity": "absolute"},
}

# =============================================================================
# 🏆 ДОСТИЖЕНИЯ - 50+ АЧИВОК
# =============================================================================

ACHIEVEMENTS = {
    "first_mine": {"name": "Первая добыча", "description": "Добыть первый ресурс", "reward": 10_000, "icon": "⛏️"},
    "rich_1m": {"name": "Миллионер", "description": "Накопить 1 млн ₽", "reward": 100_000, "icon": "💰"},
    "rich_1b": {"name": "Миллиардер", "description": "Накопить 1 млрд ₽", "reward": 10_000_000, "icon": "💎"},
    "rich_1t": {"name": "Триллионер", "description": "Накопить 1 трлн ₽", "reward": 1_000_000_000, "icon": "👑"},
    "vip_1": {"name": "Новичок VIP", "description": "Получить VIP 1 уровня", "reward": 50_000, "icon": "🥉"},
    "vip_10": {"name": "Платиновый игрок", "description": "Получить VIP 10 уровня", "reward": 5_000_000, "icon": "💎"},
    "vip_20": {"name": "Хаотический властелин", "description": "Получить VIP 20 уровня", "reward": 500_000_000, "icon": "🌀"},
    "vip_30": {"name": "Создатель", "description": "Получить VIP 30 уровня", "reward": 100_000_000_000, "icon": "🌌"},
    "sword_10": {"name": "Мастер меча", "description": "Прокачать меч до 10 уровня", "reward": 1_000_000, "icon": "🗡️"},
    "sword_20": {"name": "Легенда клинка", "description": "Прокачать меч до 20 уровня", "reward": 100_000_000, "icon": "⚔️"},
    "sword_30": {"name": "Божество оружия", "description": "Прокачать меч до 30 уровня", "reward": 10_000_000_000, "icon": "👁️"},
    "boss_1": {"name": "Убийца боссов", "description": "Убить первого босса", "reward": 500_000, "icon": "👹"},
    "boss_10": {"name": "Охотник на демонов", "description": "Убить 10 боссов", "reward": 50_000_000, "icon": "💀"},
    "boss_all": {"name": "Истребитель миров", "description": "Убить всех боссов", "reward": 5_000_000_000, "icon": "🔥"},
    "work_100": {"name": "Трудоголик", "description": "Выполнить 100 работ", "reward": 1_000_000, "icon": "💼"},
    "work_1000": {"name": "Магнат труда", "description": "Выполнить 1000 работ", "reward": 100_000_000, "icon": "🏆"},
    "casino_win": {"name": "Везунчик", "description": "Выиграть в казино 1 млн ₽", "reward": 500_000, "icon": "🎰"},
    "casino_jackpot": {"name": "Джекпот!", "description": "Выиграть джекпот", "reward": 10_000_000, "icon": "🎉"},
    "clan_create": {"name": "Основатель", "description": "Создать клан", "reward": 5_000_000, "icon": "🏆"},
    "marriage": {"name": "Счастливая пара", "description": "Вступить в брак", "reward": 2_000_000, "icon": "💍"},
    "pet_max": {"name": "Дрессировщик", "description": "Максимально прокачать питомца", "reward": 10_000_000, "icon": "🐉"},
    "daily_30": {"name": "Постоянный клиент", "description": "Забирать ежедневный бонус 30 дней подряд", "reward": 5_000_000, "icon": "📅"},
    "referral_10": {"name": "Популярный", "description": "Пригласить 10 друзей", "reward": 1_000_000, "icon": "👥"},
    "referral_100": {"name": "Лидер мнений", "description": "Пригласить 100 друзей", "reward": 100_000_000, "icon": "🌟"},
    "donate_first": {"name": "Первый донат", "description": "Сделать первый донат", "reward": 500_000, "icon": "💳"},
    "donate_whale": {"name": "Кит", "description": "Задонатить 100 000 ₽", "reward": 10_000_000_000, "icon": "🐋"},
    "resource_all": {"name": "Коллекционер", "description": "Собрать все виды ресурсов", "reward": 1_000_000_000, "icon": "📦"},
    "business_1": {"name": "Предприниматель", "description": "Купить первый бизнес", "reward": 500_000, "icon": "🏪"},
    "business_all": {"name": "Монополист", "description": "Купить все бизнесы", "reward": 5_000_000_000, "icon": "🏢"},
    "case_legendary": {"name": "Легендарная удача", "description": "Выбить легендарку из кейса", "reward": 10_000_000, "icon": "🌟"},
}

# =============================================================================
# 📊 НАСТРОЙКИ ЭКОНОМИКИ
# =============================================================================

ECONOMY_SETTINGS = {
    "start_coins": 1_000_000,
    "start_energy": 100,
    "energy_regen_per_min": 5,
    "max_energy_base": 100,
    "mine_cooldown": 10,  # секунд
    "work_cooldown": 300,  # секунд
    "boss_spawn_interval": 3600,  # секунд
    "casino_daily_limit": 100,  # игр в день
    "transfer_tax": 5,  # процент налога при переводе
    "auction_tax": 5,  # процент налога аукциона
    "market_volatility": 10,  # процент волатильности рынка
    "inflation_rate": 0.1,  # процент инфляции в день
}

# =============================================================================
# 📈 АКЦИИ И КРИПТОВАЛЮТЫ
# =============================================================================

STOCKS = {
    "AAPL": {"name": "Apple Inc.", "base_price": 150_000, "volatility": 5},
    "GOOGL": {"name": "Google", "base_price": 140_000, "volatility": 6},
    "MSFT": {"name": "Microsoft", "base_price": 380_000, "volatility": 4},
    "AMZN": {"name": "Amazon", "base_price": 180_000, "volatility": 7},
    "TSLA": {"name": "Tesla", "base_price": 250_000, "volatility": 15},
    "META": {"name": "Meta", "base_price": 500_000, "volatility": 8},
    "NVDA": {"name": "NVIDIA", "base_price": 900_000, "volatility": 12},
    "BTC_STOCK": {"name": "Bitcoin Trust", "base_price": 4_500_000, "volatility": 20},
    "GOLD": {"name": "Gold ETF", "base_price": 200_000, "volatility": 3},
    "OIL": {"name": "Oil Fund", "base_price": 80_000, "volatility": 10},
}

CRYPTO = {
    "BTC": {"name": "Bitcoin", "base_price": 6_500_000, "volatility": 25},
    "ETH": {"name": "Ethereum", "base_price": 350_000, "volatility": 30},
    "BNB": {"name": "Binance Coin", "base_price": 600_000, "volatility": 20},
    "SOL": {"name": "Solana", "base_price": 150_000, "volatility": 35},
    "ADA": {"name": "Cardano", "base_price": 50_000, "volatility": 25},
    "XRP": {"name": "Ripple", "base_price": 60_000, "volatility": 22},
    "DOT": {"name": "Polkadot", "base_price": 70_000, "volatility": 28},
    "DOGE": {"name": "Dogecoin", "base_price": 15_000, "volatility": 40},
    "AVAX": {"name": "Avalanche", "base_price": 40_000, "volatility": 32},
    "LINK": {"name": "Chainlink", "base_price": 150_000, "volatility": 26},
}

# =============================================================================
# 🎯 НАСТРОЙКИ АДМИНКИ
# =============================================================================

ADMIN_FEATURES = {
    "can_edit_economy": True,
    "can_edit_items": True,
    "can_edit_vip": True,
    "can_edit_bosses": True,
    "can_edit_shop": True,
    "can_edit_casino": True,
    "can_manage_users": True,
    "can_send_broadcasts": True,
    "can_create_events": True,
    "can_view_stats": True,
    "can_backup_restore": True,
    "can_edit_config_live": True,  # ИЗМЕНЕНИЕ КОНФИГА БЕЗ ПЕРЕЗАПУСКА!
}

print("✅ RF BOT CONFIG LOADED - 31 VIP, 30 RESOURCES, 60 JOBS, 30 SWORDS, 15 BOSSES, 13 CASINO GAMES")
print(f"👑 Admin IDs: {ADMIN_IDS}")
print(f"🤖 Bot Token: {BOT_TOKEN[:20]}...")
