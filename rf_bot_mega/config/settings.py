# RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ ВЕРСИЯ
# ПОЛНАЯ КОНФИГУРАЦИЯ ИГРЫ

import os
from typing import Dict, List, Any

# ============================================================================
# 🔐 ОСНОВНЫЕ НАСТРОЙКИ
# ============================================================================

BOT_TOKEN = "8725383231:AAGcH3O7I0Ce22eJYXsOoeyZITa4Dgm_GIQ"
BOT_NAME = "RF Bot"
ADMIN_IDS = [5277185959, 5120305949]
SUPER_ADMIN_ID = 5277185959

# База данных
DATABASE_URL = "sqlite:///rf_bot_mega.db"
REDIS_URL = "redis://localhost:6379/0"

# Логирование
LOG_LEVEL = "INFO"
LOG_FILE = "logs/rf_bot.log"

# ============================================================================
# 👑 VIP УРОВНИ (31 УРОВЕНЬ)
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
# ⛏️ РЕСУРСЫ ШАХТЫ (30 ВИДОВ)
# ============================================================================

MINE_RESOURCES: Dict[int, Dict[str, Any]] = {
    1: {"name": "🪨 Камень", "min_drop": 10, "max_drop": 50, "exp": 10, "price": 100, "energy_cost": 5},
    2: {"name": "⚙️ Железо", "min_drop": 8, "max_drop": 30, "exp": 20, "price": 500, "energy_cost": 8},
    3: {"name": "🥉 Медь", "min_drop": 8, "max_drop": 25, "exp": 25, "price": 800, "energy_cost": 10},
    4: {"name": "🥈 Серебро", "min_drop": 6, "max_drop": 20, "exp": 30, "price": 1500, "energy_cost": 12},
    5: {"name": "🥇 Золото", "min_drop": 5, "max_drop": 15, "exp": 40, "price": 5000, "energy_cost": 15},
    6: {"name": "💎 Алмаз", "min_drop": 4, "max_drop": 12, "exp": 60, "price": 25000, "energy_cost": 20},
    7: {"name": "🔴 Рубин", "min_drop": 3, "max_drop": 10, "exp": 80, "price": 50000, "energy_cost": 25},
    8: {"name": "🟢 Изумруд", "min_drop": 3, "max_drop": 10, "exp": 90, "price": 75000, "energy_cost": 30},
    9: {"name": "🔵 Сапфир", "min_drop": 2, "max_drop": 8, "exp": 100, "price": 100000, "energy_cost": 35},
    10: {"name": "💜 Аметист", "min_drop": 2, "max_drop": 8, "exp": 110, "price": 150000, "energy_cost": 40},
    11: {"name": "⚪ Мифрил", "min_drop": 2, "max_drop": 6, "exp": 140, "price": 500000, "energy_cost": 50},
    12: {"name": "🟡 Адамантий", "min_drop": 2, "max_drop": 5, "exp": 160, "price": 1000000, "energy_cost": 60},
    13: {"name": "⚫ Оникс", "min_drop": 2, "max_drop": 5, "exp": 180, "price": 2500000, "energy_cost": 70},
    14: {"name": "🔹 Титан", "min_drop": 1, "max_drop": 4, "exp": 200, "price": 5000000, "energy_cost": 80},
    15: {"name": "🌀 Обсидиан", "min_drop": 1, "max_drop": 3, "exp": 240, "price": 10000000, "energy_cost": 100},
    16: {"name": "✨ Мифрил+", "min_drop": 1, "max_drop": 3, "exp": 300, "price": 25000000, "energy_cost": 120},
    17: {"name": "💠 Орихалк", "min_drop": 1, "max_drop": 2, "exp": 400, "price": 50000000, "energy_cost": 150},
    18: {"name": "🔥 Вулканит", "min_drop": 1, "max_drop": 2, "exp": 500, "price": 100000000, "energy_cost": 200},
    19: {"name": "❄️ Криолит", "min_drop": 1, "max_drop": 2, "exp": 600, "price": 250000000, "energy_cost": 250},
    20: {"name": "💎 Космит", "min_drop": 1, "max_drop": 1, "exp": 1000, "price": 1000000000, "energy_cost": 300},
    21: {"name": "⭐ Звездный", "min_drop": 1, "max_drop": 1, "exp": 2000, "price": 5000000000, "energy_cost": 400},
    22: {"name": "🌌 Хаотит", "min_drop": 1, "max_drop": 1, "exp": 5000, "price": 25000000000, "energy_cost": 500},
    23: {"name": "💀 Некротит", "min_drop": 1, "max_drop": 1, "exp": 10000, "price": 100000000000, "energy_cost": 600},
    24: {"name": "😇 Святит", "min_drop": 1, "max_drop": 1, "exp": 25000, "price": 500000000000, "energy_cost": 700},
    25: {"name": "👑 Королит", "min_drop": 1, "max_drop": 1, "exp": 50000, "price": 2500000000000, "energy_cost": 800},
    26: {"name": "∞ Бесконечность", "min_drop": 1, "max_drop": 1, "exp": 100000, "price": 10000000000000, "energy_cost": 900},
    27: {"name": "🔥 Абсолютит", "min_drop": 1, "max_drop": 1, "exp": 250000, "price": 50000000000000, "energy_cost": 1000},
    28: {"name": "💎 Создатель", "min_drop": 1, "max_drop": 1, "exp": 500000, "price": 250000000000000, "energy_cost": 1200},
    29: {"name": "👁️ Всевидящий", "min_drop": 1, "max_drop": 1, "exp": 1000000, "price": 1000000000000000, "energy_cost": 1500},
    30: {"name": "🌀 Изначальный", "min_drop": 1, "max_drop": 1, "exp": 5000000, "price": 10000000000000000, "energy_cost": 2000},
}

# ============================================================================
# 💼 ПРОФЕССИИ (60+)
# ============================================================================

PROFESSIONS: Dict[int, Dict[str, Any]] = {
    # Начальный уровень (1-10)
    1: {"name": "👷‍♂️ Строитель", "min_earn": 10000, "max_earn": 25000, "exp": 100, "cooldown": 300, "req_vip": 0},
    2: {"name": "🚕 Таксист", "min_earn": 15000, "max_earn": 35000, "exp": 120, "cooldown": 300, "req_vip": 0},
    3: {"name": "⚡ Электрик", "min_earn": 20000, "max_earn": 45000, "exp": 150, "cooldown": 300, "req_vip": 0},
    4: {"name": "💻 Программист", "min_earn": 30000, "max_earn": 60000, "exp": 180, "cooldown": 300, "req_vip": 0},
    5: {"name": "🏥 Врач", "min_earn": 40000, "max_earn": 80000, "exp": 200, "cooldown": 300, "req_vip": 0},
    6: {"name": "👨‍🍳 Повар", "min_earn": 25000, "max_earn": 50000, "exp": 150, "cooldown": 300, "req_vip": 0},
    7: {"name": "👨‍🌾 Фермер", "min_earn": 30000, "max_earn": 60000, "exp": 160, "cooldown": 300, "req_vip": 0},
    8: {"name": "👮‍♂️ Полицейский", "min_earn": 45000, "max_earn": 90000, "exp": 220, "cooldown": 300, "req_vip": 0},
    9: {"name": "👨‍🚒 Пожарный", "min_earn": 50000, "max_earn": 100000, "exp": 250, "cooldown": 300, "req_vip": 0},
    10: {"name": "👩‍🏫 Учитель", "min_earn": 35000, "max_earn": 70000, "exp": 180, "cooldown": 300, "req_vip": 0},
    # Средний уровень (11-30)
    11: {"name": "⛏️ Шахтер", "min_earn": 100000, "max_earn": 200000, "exp": 350, "cooldown": 300, "req_vip": 1},
    12: {"name": "🎨 Художник", "min_earn": 150000, "max_earn": 300000, "exp": 400, "cooldown": 300, "req_vip": 1},
    13: {"name": "🎤 Певец", "min_earn": 200000, "max_earn": 400000, "exp": 450, "cooldown": 300, "req_vip": 2},
    14: {"name": "⚽ Спортсмен", "min_earn": 300000, "max_earn": 600000, "exp": 500, "cooldown": 300, "req_vip": 2},
    15: {"name": "🧙‍♂️ Маг", "min_earn": 500000, "max_earn": 1000000, "exp": 600, "cooldown": 300, "req_vip": 3},
    16: {"name": "⚔️ Воин", "min_earn": 750000, "max_earn": 1500000, "exp": 700, "cooldown": 300, "req_vip": 3},
    17: {"name": "🏹 Лучник", "min_earn": 1000000, "max_earn": 2000000, "exp": 800, "cooldown": 300, "req_vip": 4},
    18: {"name": "👨‍🔬 Ученый", "min_earn": 1500000, "max_earn": 3000000, "exp": 900, "cooldown": 300, "req_vip": 4},
    19: {"name": "👨‍✈️ Пилот", "min_earn": 2000000, "max_earn": 4000000, "exp": 1000, "cooldown": 300, "req_vip": 5},
    20: {"name": "🤵‍♂️ Банкир", "min_earn": 3000000, "max_earn": 6000000, "exp": 1200, "cooldown": 300, "req_vip": 5},
    # Высокий уровень (21-40)
    21: {"name": "🦸‍♂️ Супергерой", "min_earn": 10000000, "max_earn": 20000000, "exp": 2000, "cooldown": 300, "req_vip": 7},
    22: {"name": "🛸 Космонавт", "min_earn": 25000000, "max_earn": 50000000, "exp": 3000, "cooldown": 300, "req_vip": 10},
    23: {"name": "🐉 Драконовластелин", "min_earn": 50000000, "max_earn": 100000000, "exp": 5000, "cooldown": 300, "req_vip": 12},
    24: {"name": "👑 Император", "min_earn": 100000000, "max_earn": 200000000, "exp": 7500, "cooldown": 300, "req_vip": 15},
    25: {"name": "🌌 Повелитель галактик", "min_earn": 250000000, "max_earn": 500000000, "exp": 10000, "cooldown": 300, "req_vip": 18},
    26: {"name": "🌀 Властелин хаоса", "min_earn": 500000000, "max_earn": 1000000000, "exp": 15000, "cooldown": 300, "req_vip": 20},
    27: {"name": "😇 Архангел", "min_earn": 1000000000, "max_earn": 2000000000, "exp": 25000, "cooldown": 300, "req_vip": 22},
    28: {"name": "💀 Жнец душ", "min_earn": 2500000000, "max_earn": 5000000000, "exp": 40000, "cooldown": 300, "req_vip": 24},
    29: {"name": "🪐 Творец миров", "min_earn": 5000000000, "max_earn": 10000000000, "exp": 60000, "cooldown": 300, "req_vip": 26},
    30: {"name": "∞ Бесконечный", "min_earn": 10000000000, "max_earn": 25000000000, "exp": 100000, "cooldown": 300, "req_vip": 28},
}

# ============================================================================
# 🗡️ МЕЧИ (30 УРОВНЕЙ)
# ============================================================================

SWORDS: Dict[int, Dict[str, Any]] = {
    1: {"name": "🗡️ Деревянный", "damage": 5, "upgrade_cost": 0, "resources": {}},
    2: {"name": "🗡️ Каменный", "damage": 10, "upgrade_cost": 5000, "resources": {1: 50}},
    3: {"name": "🗡️ Медный", "damage": 15, "upgrade_cost": 25000, "resources": {1: 100, 2: 30, 3: 20}},
    4: {"name": "🗡️ Железный", "damage": 22, "upgrade_cost": 100000, "resources": {1: 200, 2: 80, 3: 40}},
    5: {"name": "🗡️ Серебряный", "damage": 30, "upgrade_cost": 300000, "resources": {1: 400, 2: 150, 4: 20}},
    6: {"name": "🗡️ Золотой", "damage": 40, "upgrade_cost": 1000000, "resources": {1: 600, 2: 300, 5: 30}},
    7: {"name": "🗡️ Алмазный", "damage": 55, "upgrade_cost": 5000000, "resources": {1: 1000, 2: 500, 6: 10}},
    8: {"name": "🗡️ Рубиновый", "damage": 75, "upgrade_cost": 15000000, "resources": {1: 1500, 2: 800, 7: 10}},
    9: {"name": "🗡️ Изумрудный", "damage": 100, "upgrade_cost": 35000000, "resources": {1: 2500, 2: 1200, 8: 10}},
    10: {"name": "🗡️ Сапфировый", "damage": 130, "upgrade_cost": 75000000, "resources": {1: 3500, 2: 1600, 9: 10}},
    11: {"name": "🗡️ Аметистовый", "damage": 170, "upgrade_cost": 150000000, "resources": {1: 5000, 2: 2500, 10: 10}},
    12: {"name": "🗡️ Мифриловый", "damage": 220, "upgrade_cost": 300000000, "resources": {1: 7500, 2: 3500, 11: 5}},
    13: {"name": "🗡️ Адамантиевый", "damage": 280, "upgrade_cost": 600000000, "resources": {1: 10000, 2: 5000, 12: 5}},
    14: {"name": "🗡️ Ониксовый", "damage": 350, "upgrade_cost": 1200000000, "resources": {1: 15000, 2: 7500, 13: 5}},
    15: {"name": "🗡️ Титановый", "damage": 450, "upgrade_cost": 2500000000, "resources": {1: 25000, 2: 10000, 14: 5}},
    16: {"name": "🗡️ Обсидиановый", "damage": 600, "upgrade_cost": 5000000000, "resources": {1: 40000, 2: 15000, 15: 5}},
    17: {"name": "🗡️ Легендарный", "damage": 800, "upgrade_cost": 10000000000, "resources": {1: 60000, 2: 25000, 6: 30, 7: 15}},
    18: {"name": "🗡️ Божественный", "damage": 1100, "upgrade_cost": 25000000000, "resources": {1: 100000, 2: 40000, 6: 60, 7: 30, 11: 10}},
    19: {"name": "🗡️ Космический", "damage": 1500, "upgrade_cost": 50000000000, "resources": {1: 200000, 2: 80000, 6: 100, 7: 50, 11: 20}},
    20: {"name": "🗡️ Хаотический", "damage": 2500, "upgrade_cost": 100000000000, "resources": {1: 500000, 2: 200000, 6: 200, 7: 100, 11: 50}},
    21: {"name": "🗡️ Клинок творца", "damage": 5000, "upgrade_cost": 250000000000, "resources": {1: 1000000, 2: 500000, 6: 500, 7: 250, 11: 100}},
    22: {"name": "🗡️ Абсолютный", "damage": 10000, "upgrade_cost": 500000000000, "resources": {1: 2000000, 2: 1000000, 6: 1000, 7: 500, 11: 250}},
    23: {"name": "🗡️ Бесконечный", "damage": 25000, "upgrade_cost": 1000000000000, "resources": {1: 5000000, 2: 2000000, 6: 2500, 7: 1000, 11: 500}},
    24: {"name": "🗡️ Бездны", "damage": 50000, "upgrade_cost": 2500000000000, "resources": {1: 10000000, 2: 5000000, 6: 5000, 7: 2500, 11: 1000}},
    25: {"name": "🗡️ Вселенной", "damage": 100000, "upgrade_cost": 5000000000000, "resources": {1: 25000000, 2: 10000000, 6: 10000, 7: 5000, 11: 2500}},
    26: {"name": "🗡️ Создателя", "damage": 250000, "upgrade_cost": 10000000000000, "resources": {1: 50000000, 2: 25000000, 6: 25000, 7: 10000, 11: 5000}},
    27: {"name": "🗡️ Архитектора", "damage": 500000, "upgrade_cost": 25000000000000, "resources": {1: 100000000, 2: 50000000, 6: 50000, 7: 25000, 11: 10000}},
    28: {"name": "🗡️ Вседержителя", "damage": 1000000, "upgrade_cost": 50000000000000, "resources": {1: 250000000, 2: 100000000, 6: 100000, 7: 50000, 11: 25000}},
    29: {"name": "🗡️ Всевидящего", "damage": 5000000, "upgrade_cost": 100000000000000, "resources": {1: 500000000, 2: 250000000, 6: 250000, 7: 100000, 11: 50000}},
    30: {"name": "🗡️ Изначальный", "damage": 25000000, "upgrade_cost": 500000000000000, "resources": {1: 1000000000, 2: 500000000, 6: 1000000, 7: 500000, 11: 250000}},
}

# ============================================================================
# 👹 БОССЫ (15 ВИДОВ)
# ============================================================================

BOSSES: Dict[int, Dict[str, Any]] = {
    1: {"name": "🧟 Гоблин-шаман", "hp": 100000, "reward": 5000000, "hit_reward": 50000, "top1_reward": 1500000, "duration": 3600},
    2: {"name": "🗿 Горный тролль", "hp": 250000, "reward": 15000000, "hit_reward": 150000, "top1_reward": 4500000, "duration": 3600},
    3: {"name": "🐉 Огненный дракон", "hp": 500000, "reward": 50000000, "hit_reward": 500000, "top1_reward": 15000000, "duration": 7200},
    4: {"name": "💀 Лич-некромант", "hp": 1000000, "reward": 100000000, "hit_reward": 1000000, "top1_reward": 30000000, "duration": 7200},
    5: {"name": "👹 Архидемон", "hp": 2500000, "reward": 250000000, "hit_reward": 2500000, "top1_reward": 75000000, "duration": 14400},
    6: {"name": "🐲 Древний дракон", "hp": 5000000, "reward": 500000000, "hit_reward": 5000000, "top1_reward": 150000000, "duration": 14400},
    7: {"name": "😈 Повелитель бездны", "hp": 10000000, "reward": 1000000000, "hit_reward": 10000000, "top1_reward": 300000000, "duration": 28800},
    8: {"name": "👑 Король-лич", "hp": 25000000, "reward": 2500000000, "hit_reward": 25000000, "top1_reward": 750000000, "duration": 28800},
    9: {"name": "🌌 Космический ужас", "hp": 50000000, "reward": 5000000000, "hit_reward": 50000000, "top1_reward": 1500000000, "duration": 43200},
    10: {"name": "🌀 Хаосит", "hp": 100000000, "reward": 10000000000, "hit_reward": 100000000, "top1_reward": 3000000000, "duration": 43200},
    11: {"name": "💀 Некротит", "hp": 250000000, "reward": 25000000000, "hit_reward": 250000000, "top1_reward": 7500000000, "duration": 86400},
    12: {"name": "😇 Святит", "hp": 500000000, "reward": 50000000000, "hit_reward": 500000000, "top1_reward": 15000000000, "duration": 86400},
    13: {"name": "👑 Королит", "hp": 1000000000, "reward": 100000000000, "hit_reward": 1000000000, "top1_reward": 30000000000, "duration": 172800},
    14: {"name": "∞ Бесконечный", "hp": 2500000000, "reward": 250000000000, "hit_reward": 2500000000, "top1_reward": 75000000000, "duration": 172800},
    15: {"name": "🌀 Абсолют", "hp": 10000000000, "reward": 1000000000000, "hit_reward": 10000000000, "top1_reward": 300000000000, "duration": 259200},
}

# ============================================================================
# 🎰 КАЗИНО (13 ИГР)
# ============================================================================

CASINO_GAMES: Dict[str, Dict[str, Any]] = {
    "roulette": {"name": "🎡 Рулетка", "min_bet": 10000, "max_bet": 10000000, "max_win": 350000000, "rtp": 95},
    "slots": {"name": "🎰 Слоты", "min_bet": 10000, "max_bet": 10000000, "max_win": 500000000, "rtp": 92},
    "dice": {"name": "🎲 Кости", "min_bet": 5000, "max_bet": 5000000, "max_win": 20000000, "rtp": 96},
    "blackjack": {"name": "🃏 Блэкджек", "min_bet": 10000, "max_bet": 10000000, "max_win": 25000000, "rtp": 97},
    "crash": {"name": "⚡ Краш", "min_bet": 10000, "max_bet": 10000000, "max_win": 50000000, "rtp": 94},
    "guess_number": {"name": "🎯 Угадай число", "min_bet": 5000, "max_bet": 5000000, "max_win": 25000000, "rtp": 90},
    "coin_flip": {"name": "🪙 Орел/Решка", "min_bet": 5000, "max_bet": 5000000, "max_win": 10000000, "rtp": 95},
    "poker": {"name": "🎰 Покер", "min_bet": 50000, "max_bet": 50000000, "max_win": 100000000, "rtp": 96},
    "baccarat": {"name": "🎰 Баккара", "min_bet": 20000, "max_bet": 20000000, "max_win": 39000000, "rtp": 97},
    "craps": {"name": "🎲 Крэпс", "min_bet": 10000, "max_bet": 10000000, "max_win": 20000000, "rtp": 95},
    "wheel": {"name": "🎡 Колесо", "min_bet": 10000, "max_bet": 10000000, "max_win": 500000000, "rtp": 93},
    "keno": {"name": "🎯 Кено", "min_bet": 10000, "max_bet": 10000000, "max_win": 500000000, "rtp": 91},
    "horse_racing": {"name": "🏇 Скачки", "min_bet": 10000, "max_bet": 10000000, "max_win": 50000000, "rtp": 94},
}

# ============================================================================
# 🎁 ДОНАТ НАБОРЫ
# ============================================================================

DONATE_PACKS: Dict[int, Dict[str, Any]] = {
    # Базовые наборы
    1: {"name": "🎁 Стартовый", "price_rub": 50, "coins": 500000, "gems": 500, "items": {"energy_potion_small": 5}},
    2: {"name": "⛏️ Шахтерский", "price_rub": 100, "coins": 1000000, "gems": 1000, "items": {"stone": 1000, "iron": 500}},
    3: {"name": "⚔️ Воинский", "price_rub": 150, "coins": 2000000, "gems": 2000, "items": {"iron_sword": 1, "iron_shield": 1}},
    4: {"name": "🔮 Магический", "price_rub": 200, "coins": 3000000, "gems": 3000, "items": {"magic_potion": 10}},
    5: {"name": "💎 Алмазный", "price_rub": 500, "coins": 10000000, "gems": 10000, "items": {"diamond": 100}},
    6: {"name": "🌟 Легендарный", "price_rub": 1000, "coins": 25000000, "gems": 25000, "items": {"legendary_sword": 1, "legendary_case": 10}},
    # VIP наборы
    7: {"name": "👑 VIP 1 месяц", "price_rub": 1500, "vip_level": 5, "vip_days": 30, "coins": 5000000, "gems": 5000},
    8: {"name": "👑 VIP 3 месяца", "price_rub": 4000, "vip_level": 8, "vip_days": 90, "coins": 20000000, "gems": 20000},
    9: {"name": "👑 VIP 6 месяцев", "price_rub": 7000, "vip_level": 10, "vip_days": 180, "coins": 50000000, "gems": 50000},
    10: {"name": "👑 VIP 1 год", "price_rub": 10000, "vip_level": 12, "vip_days": 365, "coins": 100000000, "gems": 100000},
    11: {"name": "👑 VIP навсегда", "price_rub": 25000, "vip_level": 15, "vip_days": 99999, "coins": 500000000, "gems": 500000},
    # Премиум наборы
    12: {"name": "🏆 Мега набор", "price_rub": 15000, "vip_level": 10, "vip_days": 30, "coins": 100000000, "gems": 100000, "items": {"legendary_case": 5, "business_small": 3}},
    13: {"name": "💀 Бессмертный", "price_rub": 25000, "vip_level": 15, "vip_days": 90, "coins": 500000000, "gems": 500000, "items": {"legendary_case": 10, "business_medium": 5}},
    14: {"name": "🌌 Космический", "price_rub": 50000, "vip_level": 20, "vip_days": 180, "coins": 2500000000, "gems": 2500000, "items": {"cosmic_case": 25, "all_businesses": 1}},
    15: {"name": "👑 Имперский", "price_rub": 75000, "vip_level": 25, "vip_days": 365, "coins": 10000000000, "gems": 10000000, "items": {"divine_case": 50, "all_weapons": 1}},
    16: {"name": "🌀 Абсолютный", "price_rub": 100000, "vip_level": 30, "vip_days": 99999, "coins": 100000000000, "gems": 100000000, "items": {"absolute_case": 100, "everything": 1}},
}

# ============================================================================
# 🏪 МАГАЗИН
# ============================================================================

SHOP_POTIONS: Dict[int, Dict[str, Any]] = {
    1: {"name": "⚡ Малое зелье энергии", "price": 10000, "effect": "energy", "value": 100},
    2: {"name": "⚡ Среднее зелье энергии", "price": 25000, "effect": "energy", "value": 250},
    3: {"name": "⚡ Большое зелье энергии", "price": 50000, "effect": "energy", "value": 500},
    4: {"name": "⚡ Мега зелье энергии", "price": 100000, "effect": "energy", "value": 1000},
    5: {"name": "⚡ Титан зелье энергии", "price": 250000, "effect": "energy", "value": 2500},
    6: {"name": "⚡ Божественное зелье", "price": 1000000, "effect": "energy", "value": 10000},
    7: {"name": "💪 Зелье силы", "price": 100000, "effect": "attack_buff", "value": 100, "duration": 3600},
    8: {"name": "🛡️ Зелье защиты", "price": 100000, "effect": "defense_buff", "value": 100, "duration": 3600},
    9: {"name": "🍀 Зелье удачи", "price": 250000, "effect": "luck_buff", "value": 200, "duration": 3600},
    10: {"name": "📚 Зелье опыта", "price": 500000, "effect": "exp_buff", "value": 300, "duration": 3600},
}

SHOP_CASES: Dict[int, Dict[str, Any]] = {
    1: {"name": "📦 Обычный", "price": 500000, "legendary_chance": 1, "max_reward": 10000000},
    2: {"name": "🔮 Редкий", "price": 2500000, "legendary_chance": 5, "max_reward": 50000000},
    3: {"name": "💎 Эпический", "price": 10000000, "legendary_chance": 15, "max_reward": 250000000},
    4: {"name": "🌟 Легендарный", "price": 50000000, "legendary_chance": 30, "max_reward": 1000000000},
    5: {"name": "👑 Божественный", "price": 250000000, "legendary_chance": 50, "max_reward": 10000000000},
    6: {"name": "🌌 Космический", "price": 1000000000, "legendary_chance": 75, "max_reward": 100000000000},
    7: {"name": "∞ Абсолютный", "price": 10000000000, "legendary_chance": 100, "max_reward": 1000000000000},
}

BUSINESSES: Dict[int, Dict[str, Any]] = {
    1: {"name": "🏪 Маленький магазин", "price": 1000000, "income_per_hour": 100000, "payback_time": 10},
    2: {"name": "🏭 Ресторан", "price": 5000000, "income_per_hour": 500000, "payback_time": 10},
    3: {"name": "🏭 Завод", "price": 25000000, "income_per_hour": 2500000, "payback_time": 10},
    4: {"name": "🏢 Корпорация", "price": 100000000, "income_per_hour": 10000000, "payback_time": 10},
    5: {"name": "🏰 Мегакорпорация", "price": 500000000, "income_per_hour": 50000000, "payback_time": 10},
    6: {"name": "👑 Империя", "price": 2500000000, "income_per_hour": 250000000, "payback_time": 10},
    7: {"name": "🌌 Галактика", "price": 10000000000, "income_per_hour": 1000000000, "payback_time": 10},
    8: {"name": "∞ Вселенная", "price": 50000000000, "income_per_hour": 5000000000, "payback_time": 10},
}

# ============================================================================
# 🐉 ПИТОМЦЫ (30 ВИДОВ)
# ============================================================================

PETS: Dict[int, Dict[str, Any]] = {
    1: {"name": "🐕 Собака", "rarity": "common", "bonus_type": "energy", "bonus_value": 5, "evolution_level": 10},
    2: {"name": "🐈 Кошка", "rarity": "common", "bonus_type": "luck", "bonus_value": 3, "evolution_level": 10},
    3: {"name": "🦅 Орел", "rarity": "uncommon", "bonus_type": "exp", "bonus_value": 10, "evolution_level": 15},
    4: {"name": "🦊 Лиса", "rarity": "uncommon", "bonus_type": "speed", "bonus_value": 5, "evolution_level": 15},
    5: {"name": "🐺 Волк", "rarity": "rare", "bonus_type": "attack", "bonus_value": 15, "evolution_level": 20},
    6: {"name": "🐻 Медведь", "rarity": "rare", "bonus_type": "defense", "bonus_value": 15, "evolution_level": 20},
    7: {"name": "🦁 Лев", "rarity": "epic", "bonus_type": "attack", "bonus_value": 25, "evolution_level": 25},
    8: {"name": "🐯 Тигр", "rarity": "epic", "bonus_type": "speed", "bonus_value": 20, "evolution_level": 25},
    9: {"name": "🐉 Дракончик", "rarity": "legendary", "bonus_type": "all", "bonus_value": 10, "evolution_level": 30},
    10: {"name": "🦄 Единорог", "rarity": "legendary", "bonus_type": "luck", "bonus_value": 30, "evolution_level": 30},
    11: {"name": "🦖 Тираннозавр", "rarity": "epic", "bonus_type": "attack", "bonus_value": 30, "evolution_level": 35},
    12: {"name": "🦈 Акула", "rarity": "rare", "bonus_type": "speed", "bonus_value": 15, "evolution_level": 20},
    13: {"name": "🦉 Сова", "rarity": "uncommon", "bonus_type": "exp", "bonus_value": 15, "evolution_level": 15},
    14: {"name": "🦇 Летучая мышь", "rarity": "common", "bonus_type": "luck", "bonus_value": 5, "evolution_level": 10},
    15: {"name": "🐍 Змея", "rarity": "uncommon", "bonus_type": "attack", "bonus_value": 10, "evolution_level": 15},
    16: {"name": "🦎 Ящерица", "rarity": "common", "bonus_type": "defense", "bonus_value": 8, "evolution_level": 10},
    17: {"name": "🐢 Черепаха", "rarity": "common", "bonus_type": "defense", "bonus_value": 12, "evolution_level": 10},
    18: {"name": "🦀 Краб", "rarity": "common", "bonus_type": "defense", "bonus_value": 10, "evolution_level": 10},
    19: {"name": "🐙 Осьминог", "rarity": "rare", "bonus_type": "luck", "bonus_value": 20, "evolution_level": 20},
    20: {"name": "🦑 Кальмар", "rarity": "rare", "bonus_type": "speed", "bonus_value": 18, "evolution_level": 20},
    21: {"name": "🐋 Кит", "rarity": "epic", "bonus_type": "energy", "bonus_value": 40, "evolution_level": 25},
    22: {"name": "🐬 Дельфин", "rarity": "uncommon", "bonus_type": "speed", "bonus_value": 12, "evolution_level": 15},
    23: {"name": "🦐 Креветка", "rarity": "common", "bonus_type": "luck", "bonus_value": 4, "evolution_level": 10},
    24: {"name": "🦞 Лобстер", "rarity": "uncommon", "bonus_type": "defense", "bonus_value": 14, "evolution_level": 15},
    25: {"name": "🦂 Скорпион", "rarity": "rare", "bonus_type": "attack", "bonus_value": 22, "evolution_level": 20},
    26: {"name": "🕷️ Паук", "rarity": "uncommon", "bonus_type": "attack", "bonus_value": 12, "evolution_level": 15},
    27: {"name": "🦋 Бабочка", "rarity": "common", "bonus_type": "luck", "bonus_value": 6, "evolution_level": 10},
    28: {"name": "🐝 Пчела", "rarity": "common", "bonus_type": "exp", "bonus_value": 8, "evolution_level": 10},
    29: {"name": "🪶 Феникс", "rarity": "mythic", "bonus_type": "all", "bonus_value": 50, "evolution_level": 40},
    30: {"name": "🌟 Космический дракон", "rarity": "mythic", "bonus_type": "all", "bonus_value": 100, "evolution_level": 50},
}

# ============================================================================
# ✨ РУНЫ (25 ВИДОВ)
# ============================================================================

RUNES: Dict[int, Dict[str, Any]] = {
    1: {"name": "🔥 Руна огня", "type": "attack", "value": 5, "rarity": "common"},
    2: {"name": "💧 Руна воды", "type": "defense", "value": 5, "rarity": "common"},
    3: {"name": "🌪️ Руна ветра", "type": "speed", "value": 5, "rarity": "common"},
    4: {"name": "🌍 Руна земли", "type": "defense", "value": 8, "rarity": "uncommon"},
    5: {"name": "⚡ Руна молнии", "type": "attack", "value": 8, "rarity": "uncommon"},
    6: {"name": "🌙 Руна луны", "type": "luck", "value": 5, "rarity": "uncommon"},
    7: {"name": "☀️ Руна солнца", "type": "exp", "value": 10, "rarity": "rare"},
    8: {"name": "⭐ Руна звезды", "type": "all", "value": 5, "rarity": "rare"},
    9: {"name": "🌌 Руна космоса", "type": "all", "value": 10, "rarity": "epic"},
    10: {"name": "💀 Руна смерти", "type": "attack", "value": 15, "rarity": "epic"},
    11: {"name": "😇 Руна жизни", "type": "defense", "value": 15, "rarity": "epic"},
    12: {"name": "🌀 Руна хаоса", "type": "luck", "value": 20, "rarity": "legendary"},
    13: {"name": "∞ Руна бесконечности", "type": "all", "value": 15, "rarity": "legendary"},
    14: {"name": "👑 Руна короля", "type": "all", "value": 20, "rarity": "mythic"},
    15: {"name": "🐉 Руна дракона", "type": "attack", "value": 25, "rarity": "mythic"},
    16: {"name": "🛡️ Руна защиты", "type": "defense", "value": 25, "rarity": "rare"},
    17: {"name": "⚔️ Руна атаки", "type": "attack", "value": 25, "rarity": "rare"},
    18: {"name": "🍀 Руна удачи", "type": "luck", "value": 15, "rarity": "rare"},
    19: {"name": "📚 Руна мудрости", "type": "exp", "value": 20, "rarity": "epic"},
    20: {"name": "⚡ Руна скорости", "type": "speed", "value": 20, "rarity": "epic"},
    21: {"name": "💎 Руна богатства", "type": "luck", "value": 25, "rarity": "legendary"},
    22: {"name": "🔮 Руна магии", "type": "attack", "value": 30, "rarity": "legendary"},
    23: {"name": "🌟 Руна света", "type": "all", "value": 25, "rarity": "mythic"},
    24: {"name": "🌑 Руна тьмы", "type": "all", "value": 25, "rarity": "mythic"},
    25: {"name": "🌀 Руна творца", "type": "all", "value": 50, "rarity": "mythic"},
}

# ============================================================================
# 🏆 ДОСТИЖЕНИЯ (50+)
# ============================================================================

ACHIEVEMENTS: Dict[int, Dict[str, Any]] = {
    1: {"name": "Первые шаги", "description": "Начать игру", "reward": 10000, "type": "start"},
    2: {"name": "Шахтер новичок", "description": "Добыть 100 ресурсов", "reward": 50000, "type": "mine_count", "target": 100},
    3: {"name": "Опытный шахтер", "description": "Добыть 1000 ресурсов", "reward": 250000, "type": "mine_count", "target": 1000},
    4: {"name": "Мастер шахты", "description": "Добыть 10000 ресурсов", "reward": 1000000, "type": "mine_count", "target": 10000},
    5: {"name": "Легенда шахты", "description": "Добыть 100000 ресурсов", "reward": 5000000, "type": "mine_count", "target": 100000},
    6: {"name": "Первая работа", "description": "Выполнить первую работу", "reward": 25000, "type": "work_count", "target": 1},
    7: {"name": "Трудоголик", "description": "Выполнить 100 работ", "reward": 500000, "type": "work_count", "target": 100},
    8: {"name": "Рабочая лошадка", "description": "Выполнить 1000 работ", "reward": 2500000, "type": "work_count", "target": 1000},
    9: {"name": "Богач", "description": "Накопить 1 000 000 ₽", "reward": 100000, "type": "balance", "target": 1000000},
    10: {"name": "Миллионер", "description": "Накопить 10 000 000 ₽", "reward": 500000, "type": "balance", "target": 10000000},
    11: {"name": "Мультимиллионер", "description": "Накопить 100 000 000 ₽", "reward": 2500000, "type": "balance", "target": 100000000},
    12: {"name": "Миллиардер", "description": "Накопить 1 000 000 000 ₽", "reward": 10000000, "type": "balance", "target": 1000000000},
    13: {"name": "Триллионер", "description": "Накопить 1 000 000 000 000 ₽", "reward": 50000000, "type": "balance", "target": 1000000000000},
    14: {"name": "Первый босс", "description": "Участвовать в убийстве босса", "reward": 100000, "type": "boss_kill", "target": 1},
    15: {"name": "Охотник на боссов", "description": "Убить 10 боссов", "reward": 1000000, "type": "boss_kill", "target": 10},
    16: {"name": "Убийца легенд", "description": "Убить 100 боссов", "reward": 10000000, "type": "boss_kill", "target": 100},
    17: {"name": "Первый кейс", "description": "Открыть первый кейс", "reward": 50000, "type": "case_open", "target": 1},
    18: {"name": "Кейсоман", "description": "Открыть 100 кейсов", "reward": 500000, "type": "case_open", "target": 100},
    19: {"name": "Легендарка!", "description": "Выпасть легендарный предмет из кейса", "reward": 1000000, "type": "legendary_drop", "target": 1},
    20: {"name": "VIP новичок", "description": "Получить первый VIP уровень", "reward": 100000, "type": "vip_get", "target": 1},
    21: {"name": "VIP мастер", "description": "Достичь VIP 10 уровня", "reward": 5000000, "type": "vip_level", "target": 10},
    22: {"name": "VIP легенда", "description": "Достичь VIP 20 уровня", "reward": 25000000, "type": "vip_level", "target": 20},
    23: {"name": "VIP бог", "description": "Достичь VIP 30 уровня", "reward": 100000000, "type": "vip_level", "target": 30},
    24: {"name": "Первый питомец", "description": "Получить первого питомца", "reward": 75000, "type": "pet_get", "target": 1},
    25: {"name": "Любитель животных", "description": "Собрать 10 питомцев", "reward": 500000, "type": "pet_count", "target": 10},
    26: {"name": "Повелитель зверей", "description": "Собрать 30 питомцев", "reward": 5000000, "type": "pet_count", "target": 30},
    27: {"name": "Клановец", "description": "Вступить в клан", "reward": 100000, "type": "clan_join", "target": 1},
    28: {"name": "Лидер клана", "description": "Создать клан", "reward": 500000, "type": "clan_create", "target": 1},
    29: {"name": "Семьянин", "description": "Вступить в брак", "reward": 250000, "type": "marriage", "target": 1},
    30: {"name": "Азартный игрок", "description": "Сыграть в казино 100 раз", "reward": 250000, "type": "casino_play", "target": 100},
    31: {"name": "Крупный выигрыш", "description": "Выиграть 1 000 000 ₽ за раз", "reward": 500000, "type": "casino_win", "target": 1000000},
    32: {"name": "Джекпот!", "description": "Выиграть джекпот", "reward": 5000000, "type": "jackpot", "target": 1},
    33: {"name": "Предприниматель", "description": "Купить первый бизнес", "reward": 100000, "type": "business_buy", "target": 1},
    34: {"name": "Магнат", "description": "Купить 5 бизнесов", "reward": 1000000, "type": "business_count", "target": 5},
    35: {"name": "Империя", "description": "Купить все бизнесы", "reward": 10000000, "type": "business_all", "target": 1},
    36: {"name": "Коллекционер рун", "description": "Собрать 10 рун", "reward": 250000, "type": "rune_count", "target": 10},
    37: {"name": "Мастер рун", "description": "Собрать 25 рун", "reward": 2500000, "type": "rune_count", "target": 25},
    38: {"name": "Оружейник", "description": "Улучшить меч до 10 уровня", "reward": 500000, "type": "sword_level", "target": 10},
    39: {"name": "Легендарный воин", "description": "Улучшить меч до 20 уровня", "reward": 5000000, "type": "sword_level", "target": 20},
    40: {"name": "Божественный воин", "description": "Улучшить меч до 30 уровня", "reward": 50000000, "type": "sword_level", "target": 30},
    41: {"name": "Реферал", "description": "Пригласить первого друга", "reward": 50000, "type": "referral", "target": 1},
    42: {"name": "Популярный", "description": "Пригласить 10 друзей", "reward": 500000, "type": "referral", "target": 10},
    43: {"name": "Лидер мнений", "description": "Пригласить 100 друзей", "reward": 5000000, "type": "referral", "target": 100},
    44: {"name": "Ежедневка", "description": "Получить ежедневный бонус 7 дней подряд", "reward": 100000, "type": "daily_streak", "target": 7},
    45: {"name": "Неделька", "description": "Получить ежедневный бонус 30 дней подряд", "reward": 500000, "type": "daily_streak", "target": 30},
    46: {"name": "Месяц активности", "description": "Получить ежедневный бонус 90 дней подряд", "reward": 2500000, "type": "daily_streak", "target": 90},
    47: {"name": "Годовой абонент", "description": "Получить ежедневный бонус 365 дней подряд", "reward": 10000000, "type": "daily_streak", "target": 365},
    48: {"name": "Первое достижение", "description": "Получить первое достижение", "reward": 25000, "type": "achievement_get", "target": 1},
    49: {"name": "Достиженец", "description": "Получить 25 достижений", "reward": 2500000, "type": "achievement_count", "target": 25},
    50: {"name": "Мастер игры", "description": "Получить все достижения", "reward": 100000000, "type": "achievement_all", "target": 1},
}

# ============================================================================
# 📋 КВЕСТЫ
# ============================================================================

DAILY_QUESTS: List[Dict[str, Any]] = [
    {"name": "Ежедневная добыча", "description": "Добыть 50 ресурсов", "reward": 50000, "type": "mine", "target": 50},
    {"name": "Рабочий день", "description": "Выполнить 5 работ", "reward": 75000, "type": "work", "target": 5},
    {"name": "Боец", "description": "Нанести 10000 урона по боссам", "reward": 100000, "type": "boss_damage", "target": 10000},
    {"name": "Игрок", "description": "Сыграть 10 раз в казино", "reward": 50000, "type": "casino", "target": 10},
    {"name": "Коллекционер", "description": "Открыть 3 кейса", "reward": 75000, "type": "case", "target": 3},
]

WEEKLY_QUESTS: List[Dict[str, Any]] = [
    {"name": "Недельная добыча", "description": "Добыть 500 ресурсов", "reward": 500000, "type": "mine", "target": 500},
    {"name": "Недельная работа", "description": "Выполнить 50 работ", "reward": 750000, "type": "work", "target": 50},
    {"name": "Охотник на боссов", "description": "Участвовать в 5 боях с боссами", "reward": 1000000, "type": "boss_fight", "target": 5},
    {"name": "Азартная неделя", "description": "Сыграть 50 раз в казино", "reward": 500000, "type": "casino", "target": 50},
    {"name": "Щедрость", "description": "Потратить 1 000 000 ₽", "reward": 250000, "type": "spend", "target": 1000000},
]

# ============================================================================
# 📈 АКЦИИ (20+)
# ============================================================================

STOCKS: Dict[str, Dict[str, Any]] = {
    "TECH": {"name": "🔧 TechCorp", "price": 1000, "volatility": 5, "dividend": 2},
    "OIL": {"name": "🛢️ OilGas", "price": 2500, "volatility": 8, "dividend": 3},
    "GOLD": {"name": "🥇 GoldMine", "price": 5000, "volatility": 3, "dividend": 1},
    "CRYPTO": {"name": "₿ CryptoFund", "price": 10000, "volatility": 15, "dividend": 0},
    "AUTO": {"name": "🚗 AutoIndustry", "price": 1500, "volatility": 6, "dividend": 2.5},
    "FOOD": {"name": "🍔 FoodChain", "price": 800, "volatility": 4, "dividend": 3},
    "BANK": {"name": "🏦 MegaBank", "price": 3000, "volatility": 4, "dividend": 4},
    "ENERGY": {"name": "⚡ EnergyPlus", "price": 2000, "volatility": 5, "dividend": 3.5},
    "SPACE": {"name": "🚀 SpaceExploration", "price": 15000, "volatility": 20, "dividend": 0},
    "AI": {"name": "🤖 AI_Tech", "price": 8000, "volatility": 12, "dividend": 1},
    "HEALTH": {"name": "💊 HealthCare", "price": 4000, "volatility": 3, "dividend": 2},
    "RETAIL": {"name": "🛒 RetailGiant", "price": 1200, "volatility": 5, "dividend": 2.5},
    "MEDIA": {"name": "📺 MediaGroup", "price": 900, "volatility": 7, "dividend": 1.5},
    "REAL_ESTATE": {"name": "🏠 RealEstate", "price": 6000, "volatility": 4, "dividend": 4},
    "MINING": {"name": "⛏️ MiningCorp", "price": 3500, "volatility": 6, "dividend": 3},
    "DEFENSE": {"name": "🛡️ DefenseSys", "price": 5500, "volatility": 5, "dividend": 2},
    "TRANSPORT": {"name": "✈️ TransportCo", "price": 2200, "volatility": 6, "dividend": 2.5},
    "AGRO": {"name": "🌾 AgroHoldings", "price": 700, "volatility": 4, "dividend": 3},
    "PHARMA": {"name": "💉 PharmaLab", "price": 4500, "volatility": 5, "dividend": 2},
    "ECO": {"name": "🌱 EcoEnergy", "price": 3200, "volatility": 8, "dividend": 1.5},
}

# ============================================================================
# 🪙 КРИПТОВАЛЮТЫ (15+)
# ============================================================================

CRYPTOCURRENCIES: Dict[str, Dict[str, Any]] = {
    "BTC": {"name": "₿ Bitcoin", "price": 5000000, "volatility": 10, "staking_reward": 5},
    "ETH": {"name": "Ξ Ethereum", "price": 300000, "volatility": 12, "staking_reward": 6},
    "USDT": {"name": "₮ Tether", "price": 100, "volatility": 1, "staking_reward": 10},
    "BNB": {"name": "🅱️ BNB", "price": 40000, "volatility": 8, "staking_reward": 7},
    "SOL": {"name": "🌞 Solana", "price": 15000, "volatility": 15, "staking_reward": 8},
    "ADA": {"name": "₳ Cardano", "price": 5000, "volatility": 10, "staking_reward": 6},
    "XRP": {"name": "✕ XRP", "price": 6000, "volatility": 9, "staking_reward": 5},
    "DOT": {"name": "● Polkadot", "price": 8000, "volatility": 11, "staking_reward": 7},
    "DOGE": {"name": "🐕 Dogecoin", "price": 1000, "volatility": 20, "staking_reward": 10},
    "AVAX": {"name": "🔺 Avalanche", "price": 30000, "volatility": 13, "staking_reward": 8},
    "SHIB": {"name": "🐕 Shiba Inu", "price": 100, "volatility": 25, "staking_reward": 15},
    "MATIC": {"name": "🔷 Polygon", "price": 10000, "volatility": 12, "staking_reward": 7},
    "LTC": {"name": "Ł Litecoin", "price": 10000, "volatility": 8, "staking_reward": 5},
    "LINK": {"name": "🔗 Chainlink", "price": 15000, "volatility": 10, "staking_reward": 6},
    "UNI": {"name": "🦄 Uniswap", "price": 8000, "volatility": 14, "staking_reward": 8},
}

# ============================================================================
# 🎉 ИВЕНТЫ
# ============================================================================

EVENT_TYPES: Dict[str, Dict[str, Any]] = {
    "x2_coins": {"name": "x2 Монеты", "multiplier": 2, "duration_default": 3600},
    "x3_coins": {"name": "x3 Монеты", "multiplier": 3, "duration_default": 1800},
    "x2_exp": {"name": "x2 Опыт", "multiplier": 2, "duration_default": 3600},
    "x2_resources": {"name": "x2 Ресурсы", "multiplier": 2, "duration_default": 3600},
    "x2_casino": {"name": "x2 Удача в казино", "multiplier": 2, "duration_default": 1800},
    "shop_discount": {"name": "Скидка в магазине", "discount": 20, "duration_default": 7200},
    "free_energy": {"name": "Бесплатная энергия", "energy_restore": 100, "duration_default": 3600},
    "boss_rush": {"name": "Босс Раш", "boss_spawn_rate": 2, "duration_default": 7200},
    "double_daily": {"name": "Двойной ежедневный бонус", "multiplier": 2, "duration_default": 86400},
    "legendary_drop": {"name": "Повышенный шанс легендарки", "chance_boost": 50, "duration_default": 3600},
}

# ============================================================================
# ⚙️ СИСТЕМНЫЕ НАСТРОЙКИ
# ============================================================================

GAME_SETTINGS: Dict[str, Any] = {
    "start_balance": 1000000,
    "start_energy": 100,
    "max_energy": 5000000,
    "energy_regen_per_minute": 10,
    "mine_cooldown": 10,
    "work_cooldown": 300,
    "boss_cooldown": 60,
    "casino_cooldown": 5,
    "daily_bonus_time": 86400,
    "clan_create_cost": 100000000,
    "marriage_cost": 10000000,
    "auction_commission": 5,
    "referral_bonus": 10,
    "referral_percentage": 5,
    "max_referrals": 1000,
    "max_friends": 500,
    "max_clan_members": 100,
    "max_inventory_slots": 500,
    "max_active_quests": 10,
    "max_active_events": 5,
    "maintenance_mode": False,
    "maintenance_message": "Технические работы. Скоро вернемся!",
}

# ============================================================================
# 🔧 АДМИН НАСТРОЙКИ
# ============================================================================

ADMIN_SETTINGS: Dict[str, Any] = {
    "enable_logs": True,
    "log_level": "INFO",
    "backup_interval_hours": 24,
    "auto_update_market": True,
    "market_update_interval_minutes": 5,
    "max_broadcast_per_day": 10,
    "enable_test_mode": False,
    "test_user_ids": [],
}

# ============================================================================
# 📊 СТАТИСТИКА
# ============================================================================

STATS_CATEGORIES: List[str] = [
    "total_players",
    "active_today",
    "active_week",
    "new_today",
    "new_week",
    "banned",
    "vip_players",
    "total_coins",
    "total_gems",
    "avg_balance",
    "median_balance",
    "top1_balance",
    "inflation_rate",
    "total_works",
    "total_mined",
    "total_duels",
    "total_casino_games",
    "total_cases_opened",
    "total_boss_kills",
    "total_businesses",
    "total_clans",
    "total_marriages",
    "total_pets",
    "total_donate_rub",
    "donaters_count",
    "top_donater",
    "popular_pack",
    "income_day",
    "income_week",
    "income_month",
]
