# RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ ВЕРСИЯ
# Полная конфигурация игры

import os
from typing import Dict, List, Any

# 🔥 ТОКЕН И АДМИНЫ
BOT_TOKEN = "8725383231:AAGcH3O7I0Ce22eJYXsOoeyZITa4Dgm_GIQ"
ADMIN_IDS = [5277185959, 5120305949]
BOT_NAME = "RF Bot"

# 💎 ВАЛЮТЫ
CURRENCY_MAIN = "₽"  # Основная валюта (монеты)
CURRENCY_PREMIUM = "💎"  # Премиум валюта (алмазы)
CURRENCY_DONATE = "🪙"  # Донат валюта

# 👑 VIP УРОВНИ (31 уровень: 0-30)
VIP_LEVELS: List[Dict[str, Any]] = [
    {"level": 0, "name": "⭐ Новичок", "multiplier": 1, "energy": 100, "daily_bonus": 0, "price": 0},
    {"level": 1, "name": "🥉 Бронзовый I", "multiplier": 2, "energy": 150, "daily_bonus": 10_000, "price": 100},
    {"level": 2, "name": "🥉 Бронзовый II", "multiplier": 3, "energy": 200, "daily_bonus": 25_000, "price": 250},
    {"level": 3, "name": "🥉 Бронзовый III", "multiplier": 4, "energy": 250, "daily_bonus": 50_000, "price": 500},
    {"level": 4, "name": "🥈 Серебряный I", "multiplier": 5, "energy": 300, "daily_bonus": 100_000, "price": 1_000},
    {"level": 5, "name": "🥈 Серебряный II", "multiplier": 6, "energy": 350, "daily_bonus": 150_000, "price": 1_500},
    {"level": 6, "name": "🥈 Серебряный III", "multiplier": 8, "energy": 400, "daily_bonus": 200_000, "price": 2_000},
    {"level": 7, "name": "🥇 Золотой I", "multiplier": 10, "energy": 500, "daily_bonus": 300_000, "price": 2_500},
    {"level": 8, "name": "🥇 Золотой II", "multiplier": 12, "energy": 600, "daily_bonus": 400_000, "price": 3_000},
    {"level": 9, "name": "🥇 Золотой III", "multiplier": 15, "energy": 700, "daily_bonus": 500_000, "price": 4_000},
    {"level": 10, "name": "💎 Платиновый", "multiplier": 20, "energy": 800, "daily_bonus": 750_000, "price": 5_000},
    {"level": 11, "name": "🔮 Алмазный I", "multiplier": 25, "energy": 1_000, "daily_bonus": 1_000_000, "price": 7_500},
    {"level": 12, "name": "🔮 Алмазный II", "multiplier": 30, "energy": 1_200, "daily_bonus": 1_500_000, "price": 10_000},
    {"level": 13, "name": "🔮 Алмазный III", "multiplier": 40, "energy": 1_500, "daily_bonus": 2_000_000, "price": 15_000},
    {"level": 14, "name": "👑 Королевский", "multiplier": 50, "energy": 2_000, "daily_bonus": 3_000_000, "price": 20_000},
    {"level": 15, "name": "⚡ Легендарный", "multiplier": 75, "energy": 3_000, "daily_bonus": 5_000_000, "price": 30_000},
    {"level": 16, "name": "🌟 Мифический", "multiplier": 100, "energy": 5_000, "daily_bonus": 10_000_000, "price": 40_000},
    {"level": 17, "name": "👹 Демонический", "multiplier": 150, "energy": 7_500, "daily_bonus": 20_000_000, "price": 50_000},
    {"level": 18, "name": "😇 Божественный", "multiplier": 200, "energy": 10_000, "daily_bonus": 50_000_000, "price": 75_000},
    {"level": 19, "name": "🌌 Космический", "multiplier": 300, "energy": 15_000, "daily_bonus": 100_000_000, "price": 100_000},
    {"level": 20, "name": "🌀 Хаотический", "multiplier": 500, "energy": 25_000, "daily_bonus": 250_000_000, "price": 150_000},
    {"level": 21, "name": "💀 Бессмертный", "multiplier": 750, "energy": 40_000, "daily_bonus": 500_000_000, "price": 200_000},
    {"level": 22, "name": "🐉 Драконий", "multiplier": 1_000, "energy": 60_000, "daily_bonus": 1_000_000_000, "price": 250_000},
    {"level": 23, "name": "👑 Императорский", "multiplier": 1_500, "energy": 80_000, "daily_bonus": 2_500_000_000, "price": 300_000},
    {"level": 24, "name": "∞ Бесконечный", "multiplier": 2_500, "energy": 100_000, "daily_bonus": 5_000_000_000, "price": 400_000},
    {"level": 25, "name": "🪐 Творец", "multiplier": 5_000, "energy": 150_000, "daily_bonus": 10_000_000_000, "price": 500_000},
    {"level": 26, "name": "🌠 Архитектор", "multiplier": 10_000, "energy": 250_000, "daily_bonus": 25_000_000_000, "price": 750_000},
    {"level": 27, "name": "🔥 Абсолют", "multiplier": 25_000, "energy": 500_000, "daily_bonus": 50_000_000_000, "price": 1_000_000},
    {"level": 28, "name": "💎 Вседержитель", "multiplier": 50_000, "energy": 1_000_000, "daily_bonus": 100_000_000_000, "price": 2_500_000},
    {"level": 29, "name": "👁️ Всевидящий", "multiplier": 100_000, "energy": 2_500_000, "daily_bonus": 250_000_000_000, "price": 5_000_000},
    {"level": 30, "name": "🌀 Создатель", "multiplier": 250_000, "energy": 5_000_000, "daily_bonus": 1_000_000_000_000, "price": 10_000_000},
]

# ⛏️ РЕСУРСЫ ШАХТЫ (30 видов)
MINE_RESOURCES: List[Dict[str, Any]] = [
    {"id": 1, "name": "🪨 Камень", "icon": "🪨", "min_drop": 10, "max_drop": 50, "xp": 10, "price": 100},
    {"id": 2, "name": "⚙️ Железо", "icon": "⚙️", "min_drop": 8, "max_drop": 30, "xp": 20, "price": 500},
    {"id": 3, "name": "🥉 Медь", "icon": "🥉", "min_drop": 8, "max_drop": 25, "xp": 25, "price": 800},
    {"id": 4, "name": "🥈 Серебро", "icon": "🥈", "min_drop": 6, "max_drop": 20, "xp": 30, "price": 1_500},
    {"id": 5, "name": "🥇 Золото", "icon": "🥇", "min_drop": 5, "max_drop": 15, "xp": 40, "price": 5_000},
    {"id": 6, "name": "💎 Алмаз", "icon": "💎", "min_drop": 4, "max_drop": 12, "xp": 60, "price": 25_000},
    {"id": 7, "name": "🔴 Рубин", "icon": "🔴", "min_drop": 3, "max_drop": 10, "xp": 80, "price": 50_000},
    {"id": 8, "name": "🟢 Изумруд", "icon": "🟢", "min_drop": 3, "max_drop": 10, "xp": 90, "price": 75_000},
    {"id": 9, "name": "🔵 Сапфир", "icon": "🔵", "min_drop": 2, "max_drop": 8, "xp": 100, "price": 100_000},
    {"id": 10, "name": "💜 Аметист", "icon": "💜", "min_drop": 2, "max_drop": 8, "xp": 110, "price": 150_000},
    {"id": 11, "name": "⚪ Мифрил", "icon": "⚪", "min_drop": 2, "max_drop": 6, "xp": 140, "price": 500_000},
    {"id": 12, "name": "🟡 Адамантий", "icon": "🟡", "min_drop": 2, "max_drop": 5, "xp": 160, "price": 1_000_000},
    {"id": 13, "name": "⚫ Оникс", "icon": "⚫", "min_drop": 2, "max_drop": 5, "xp": 180, "price": 2_500_000},
    {"id": 14, "name": "🔹 Титан", "icon": "🔹", "min_drop": 1, "max_drop": 4, "xp": 200, "price": 5_000_000},
    {"id": 15, "name": "🌀 Обсидиан", "icon": "🌀", "min_drop": 1, "max_drop": 3, "xp": 240, "price": 10_000_000},
    {"id": 16, "name": "✨ Мифрил+", "icon": "✨", "min_drop": 1, "max_drop": 3, "xp": 300, "price": 25_000_000},
    {"id": 17, "name": "💠 Орихалк", "icon": "💠", "min_drop": 1, "max_drop": 2, "xp": 400, "price": 50_000_000},
    {"id": 18, "name": "🔥 Вулканит", "icon": "🔥", "min_drop": 1, "max_drop": 2, "xp": 500, "price": 100_000_000},
    {"id": 19, "name": "❄️ Криолит", "icon": "❄️", "min_drop": 1, "max_drop": 2, "xp": 600, "price": 250_000_000},
    {"id": 20, "name": "💎 Космит", "icon": "💎", "min_drop": 1, "max_drop": 1, "xp": 1_000, "price": 1_000_000_000},
    {"id": 21, "name": "⭐ Звездный", "icon": "⭐", "min_drop": 1, "max_drop": 1, "xp": 2_000, "price": 5_000_000_000},
    {"id": 22, "name": "🌌 Хаотит", "icon": "🌌", "min_drop": 1, "max_drop": 1, "xp": 5_000, "price": 25_000_000_000},
    {"id": 23, "name": "💀 Некротит", "icon": "💀", "min_drop": 1, "max_drop": 1, "xp": 10_000, "price": 100_000_000_000},
    {"id": 24, "name": "😇 Святит", "icon": "😇", "min_drop": 1, "max_drop": 1, "xp": 25_000, "price": 500_000_000_000},
    {"id": 25, "name": "👑 Королит", "icon": "👑", "min_drop": 1, "max_drop": 1, "xp": 50_000, "price": 2_500_000_000_000},
    {"id": 26, "name": "∞ Бесконечность", "icon": "∞", "min_drop": 1, "max_drop": 1, "xp": 100_000, "price": 10_000_000_000_000},
    {"id": 27, "name": "🔥 Абсолютит", "icon": "🔥", "min_drop": 1, "max_drop": 1, "xp": 250_000, "price": 50_000_000_000_000},
    {"id": 28, "name": "💎 Создатель", "icon": "💎", "min_drop": 1, "max_drop": 1, "xp": 500_000, "price": 250_000_000_000_000},
    {"id": 29, "name": "👁️ Всевидящий", "icon": "👁️", "min_drop": 1, "max_drop": 1, "xp": 1_000_000, "price": 1_000_000_000_000_000},
    {"id": 30, "name": "🌀 Изначальный", "icon": "🌀", "min_drop": 1, "max_drop": 1, "xp": 5_000_000, "price": 10_000_000_000_000_000},
]

# 💼 ПРОФЕССИИ (60+)
PROFESSIONS: List[Dict[str, Any]] = [
    # Начальный уровень (1-10)
    {"id": 1, "name": "👷‍♂️ Строитель", "min_earn": 10_000, "max_earn": 25_000, "xp": 100, "cooldown": 300, "req_vip": 0},
    {"id": 2, "name": "🚕 Таксист", "min_earn": 15_000, "max_earn": 35_000, "xp": 120, "cooldown": 300, "req_vip": 0},
    {"id": 3, "name": "⚡ Электрик", "min_earn": 20_000, "max_earn": 45_000, "xp": 150, "cooldown": 300, "req_vip": 0},
    {"id": 4, "name": "💻 Программист", "min_earn": 30_000, "max_earn": 60_000, "xp": 180, "cooldown": 300, "req_vip": 0},
    {"id": 5, "name": "🏥 Врач", "min_earn": 40_000, "max_earn": 80_000, "xp": 200, "cooldown": 300, "req_vip": 0},
    {"id": 6, "name": "👨‍🍳 Повар", "min_earn": 25_000, "max_earn": 50_000, "xp": 150, "cooldown": 300, "req_vip": 0},
    {"id": 7, "name": "👨‍🌾 Фермер", "min_earn": 30_000, "max_earn": 60_000, "xp": 160, "cooldown": 300, "req_vip": 0},
    {"id": 8, "name": "👮‍♂️ Полицейский", "min_earn": 45_000, "max_earn": 90_000, "xp": 220, "cooldown": 300, "req_vip": 0},
    {"id": 9, "name": "👨‍🚒 Пожарный", "min_earn": 50_000, "max_earn": 100_000, "xp": 250, "cooldown": 300, "req_vip": 0},
    {"id": 10, "name": "👩‍🏫 Учитель", "min_earn": 35_000, "max_earn": 70_000, "xp": 180, "cooldown": 300, "req_vip": 0},
    # Средний уровень (11-30)
    {"id": 11, "name": "⛏️ Шахтер", "min_earn": 100_000, "max_earn": 200_000, "xp": 350, "cooldown": 300, "req_vip": 0},
    {"id": 12, "name": "🎨 Художник", "min_earn": 150_000, "max_earn": 300_000, "xp": 400, "cooldown": 300, "req_vip": 0},
    {"id": 13, "name": "🎤 Певец", "min_earn": 200_000, "max_earn": 400_000, "xp": 450, "cooldown": 300, "req_vip": 0},
    {"id": 14, "name": "⚽ Спортсмен", "min_earn": 300_000, "max_earn": 600_000, "xp": 500, "cooldown": 300, "req_vip": 0},
    {"id": 15, "name": "🧙‍♂️ Маг", "min_earn": 500_000, "max_earn": 1_000_000, "xp": 600, "cooldown": 300, "req_vip": 1},
    {"id": 16, "name": "⚔️ Воин", "min_earn": 750_000, "max_earn": 1_500_000, "xp": 700, "cooldown": 300, "req_vip": 0},
    {"id": 17, "name": "🏹 Лучник", "min_earn": 1_000_000, "max_earn": 2_000_000, "xp": 800, "cooldown": 300, "req_vip": 2},
    {"id": 18, "name": "👨‍🔬 Ученый", "min_earn": 1_500_000, "max_earn": 3_000_000, "xp": 900, "cooldown": 300, "req_vip": 2},
    {"id": 19, "name": "👨‍✈️ Пилот", "min_earn": 2_000_000, "max_earn": 4_000_000, "xp": 1_000, "cooldown": 300, "req_vip": 3},
    {"id": 20, "name": "🤵‍♂️ Банкир", "min_earn": 3_000_000, "max_earn": 6_000_000, "xp": 1_200, "cooldown": 300, "req_vip": 3},
    # Высокий уровень (31-60)
    {"id": 21, "name": "🦸‍♂️ Супергерой", "min_earn": 10_000_000, "max_earn": 20_000_000, "xp": 2_000, "cooldown": 300, "req_vip": 1},
    {"id": 22, "name": "🛸 Космонавт", "min_earn": 25_000_000, "max_earn": 50_000_000, "xp": 3_000, "cooldown": 300, "req_vip": 3},
    {"id": 23, "name": "🐉 Драконовластелин", "min_earn": 50_000_000, "max_earn": 100_000_000, "xp": 5_000, "cooldown": 300, "req_vip": 5},
    {"id": 24, "name": "👑 Император", "min_earn": 100_000_000, "max_earn": 200_000_000, "xp": 7_500, "cooldown": 300, "req_vip": 8},
    {"id": 25, "name": "🌌 Повелитель галактик", "min_earn": 250_000_000, "max_earn": 500_000_000, "xp": 10_000, "cooldown": 300, "req_vip": 10},
    {"id": 26, "name": "🌀 Властелин хаоса", "min_earn": 500_000_000, "max_earn": 1_000_000_000, "xp": 15_000, "cooldown": 300, "req_vip": 12},
    {"id": 27, "name": "😇 Архангел", "min_earn": 1_000_000_000, "max_earn": 2_000_000_000, "xp": 25_000, "cooldown": 300, "req_vip": 15},
    {"id": 28, "name": "💀 Жнец душ", "min_earn": 2_500_000_000, "max_earn": 5_000_000_000, "xp": 40_000, "cooldown": 300, "req_vip": 18},
    {"id": 29, "name": "🪐 Творец миров", "min_earn": 5_000_000_000, "max_earn": 10_000_000_000, "xp": 60_000, "cooldown": 300, "req_vip": 20},
    {"id": 30, "name": "∞ Бесконечный", "min_earn": 10_000_000_000, "max_earn": 25_000_000_000, "xp": 100_000, "cooldown": 300, "req_vip": 25},
]

# 🗡️ МЕЧИ (30 уровней)
SWORDS: List[Dict[str, Any]] = [
    {"level": 1, "name": "🗡️ Деревянный", "damage": 5, "upgrade_cost": 0, "resources": {}},
    {"level": 2, "name": "🗡️ Каменный", "damage": 10, "upgrade_cost": 5_000, "resources": {1: 50}},
    {"level": 3, "name": "🗡️ Медный", "damage": 15, "upgrade_cost": 25_000, "resources": {1: 100, 2: 30, 3: 20}},
    {"level": 4, "name": "🗡️ Железный", "damage": 22, "upgrade_cost": 100_000, "resources": {1: 200, 2: 80, 3: 40}},
    {"level": 5, "name": "🗡️ Серебряный", "damage": 30, "upgrade_cost": 300_000, "resources": {1: 400, 2: 150, 4: 20}},
    {"level": 6, "name": "🗡️ Золотой", "damage": 40, "upgrade_cost": 1_000_000, "resources": {1: 600, 2: 300, 5: 30}},
    {"level": 7, "name": "🗡️ Алмазный", "damage": 55, "upgrade_cost": 5_000_000, "resources": {1: 1_000, 2: 500, 6: 10}},
    {"level": 8, "name": "🗡️ Рубиновый", "damage": 75, "upgrade_cost": 15_000_000, "resources": {1: 1_500, 2: 800, 7: 10}},
    {"level": 9, "name": "🗡️ Изумрудный", "damage": 100, "upgrade_cost": 35_000_000, "resources": {1: 2_500, 2: 1_200, 8: 10}},
    {"level": 10, "name": "🗡️ Сапфировый", "damage": 130, "upgrade_cost": 75_000_000, "resources": {1: 3_500, 2: 1_600, 9: 10}},
    {"level": 11, "name": "🗡️ Аметистовый", "damage": 170, "upgrade_cost": 150_000_000, "resources": {1: 5_000, 2: 2_500, 10: 10}},
    {"level": 12, "name": "🗡️ Мифриловый", "damage": 220, "upgrade_cost": 300_000_000, "resources": {1: 7_500, 2: 3_500, 11: 5}},
    {"level": 13, "name": "🗡️ Адамантиевый", "damage": 280, "upgrade_cost": 600_000_000, "resources": {1: 10_000, 2: 5_000, 12: 5}},
    {"level": 14, "name": "🗡️ Ониксовый", "damage": 350, "upgrade_cost": 1_200_000_000, "resources": {1: 15_000, 2: 7_500, 13: 5}},
    {"level": 15, "name": "🗡️ Титановый", "damage": 450, "upgrade_cost": 2_500_000_000, "resources": {1: 25_000, 2: 10_000, 14: 5}},
    {"level": 16, "name": "🗡️ Обсидиановый", "damage": 600, "upgrade_cost": 5_000_000_000, "resources": {1: 40_000, 2: 15_000, 15: 5}},
    {"level": 17, "name": "🗡️ Легендарный", "damage": 800, "upgrade_cost": 10_000_000_000, "resources": {1: 60_000, 2: 25_000, 6: 30, 7: 15}},
    {"level": 18, "name": "🗡️ Божественный", "damage": 1_100, "upgrade_cost": 25_000_000_000, "resources": {1: 100_000, 2: 40_000, 6: 60, 7: 30, 11: 10}},
    {"level": 19, "name": "🗡️ Космический", "damage": 1_500, "upgrade_cost": 50_000_000_000, "resources": {1: 200_000, 2: 80_000, 6: 100, 7: 50, 11: 20}},
    {"level": 20, "name": "🗡️ Хаотический", "damage": 2_500, "upgrade_cost": 100_000_000_000, "resources": {1: 500_000, 2: 200_000, 6: 200, 7: 100, 11: 50}},
    {"level": 21, "name": "🗡️ Клинок творца", "damage": 5_000, "upgrade_cost": 250_000_000_000, "resources": {1: 1_000_000, 2: 500_000, 6: 500, 7: 250, 11: 100}},
    {"level": 22, "name": "🗡️ Абсолютный", "damage": 10_000, "upgrade_cost": 500_000_000_000, "resources": {1: 2_000_000, 2: 1_000_000, 6: 1_000, 7: 500, 11: 250}},
    {"level": 23, "name": "🗡️ Бесконечный", "damage": 25_000, "upgrade_cost": 1_000_000_000_000, "resources": {1: 5_000_000, 2: 2_000_000, 6: 2_500, 7: 1_000, 11: 500}},
    {"level": 24, "name": "🗡️ Бездны", "damage": 50_000, "upgrade_cost": 2_500_000_000_000, "resources": {1: 10_000_000, 2: 5_000_000, 6: 5_000, 7: 2_500, 11: 1_000}},
    {"level": 25, "name": "🗡️ Вселенной", "damage": 100_000, "upgrade_cost": 5_000_000_000_000, "resources": {1: 25_000_000, 2: 10_000_000, 6: 10_000, 7: 5_000, 11: 2_500}},
    {"level": 26, "name": "🗡️ Создателя", "damage": 250_000, "upgrade_cost": 10_000_000_000_000, "resources": {1: 50_000_000, 2: 25_000_000, 6: 25_000, 7: 10_000, 11: 5_000}},
    {"level": 27, "name": "🗡️ Архитектора", "damage": 500_000, "upgrade_cost": 25_000_000_000_000, "resources": {1: 100_000_000, 2: 50_000_000, 6: 50_000, 7: 25_000, 11: 10_000}},
    {"level": 28, "name": "🗡️ Вседержителя", "damage": 1_000_000, "upgrade_cost": 50_000_000_000_000, "resources": {1: 250_000_000, 2: 100_000_000, 6: 100_000, 7: 50_000, 11: 25_000}},
    {"level": 29, "name": "🗡️ Всевидящего", "damage": 5_000_000, "upgrade_cost": 100_000_000_000_000, "resources": {1: 500_000_000, 2: 250_000_000, 6: 250_000, 7: 100_000, 11: 50_000}},
    {"level": 30, "name": "🗡️ Изначальный", "damage": 25_000_000, "upgrade_cost": 500_000_000_000_000, "resources": {1: 1_000_000_000, 2: 500_000_000, 6: 1_000_000, 7: 500_000, 11: 250_000}},
]

# 👹 БОССЫ (15 видов)
BOSSES: List[Dict[str, Any]] = [
    {"id": 1, "name": "🧟 Гоблин-шаман", "hp": 100_000, "reward": 5_000_000, "hit_reward": 50_000, "top1_reward": 1_500_000},
    {"id": 2, "name": "🗿 Горный тролль", "hp": 250_000, "reward": 15_000_000, "hit_reward": 150_000, "top1_reward": 4_500_000},
    {"id": 3, "name": "🐉 Огненный дракон", "hp": 500_000, "reward": 50_000_000, "hit_reward": 500_000, "top1_reward": 15_000_000},
    {"id": 4, "name": "💀 Лич-некромант", "hp": 1_000_000, "reward": 100_000_000, "hit_reward": 1_000_000, "top1_reward": 30_000_000},
    {"id": 5, "name": "👹 Архидемон", "hp": 2_500_000, "reward": 250_000_000, "hit_reward": 2_500_000, "top1_reward": 75_000_000},
    {"id": 6, "name": "🐲 Древний дракон", "hp": 5_000_000, "reward": 500_000_000, "hit_reward": 5_000_000, "top1_reward": 150_000_000},
    {"id": 7, "name": "😈 Повелитель бездны", "hp": 10_000_000, "reward": 1_000_000_000, "hit_reward": 10_000_000, "top1_reward": 300_000_000},
    {"id": 8, "name": "👑 Король-лич", "hp": 25_000_000, "reward": 2_500_000_000, "hit_reward": 25_000_000, "top1_reward": 750_000_000},
    {"id": 9, "name": "🌌 Космический ужас", "hp": 50_000_000, "reward": 5_000_000_000, "hit_reward": 50_000_000, "top1_reward": 1_500_000_000},
    {"id": 10, "name": "🌀 Хаосит", "hp": 100_000_000, "reward": 10_000_000_000, "hit_reward": 100_000_000, "top1_reward": 3_000_000_000},
    {"id": 11, "name": "💀 Некротит", "hp": 250_000_000, "reward": 25_000_000_000, "hit_reward": 250_000_000, "top1_reward": 7_500_000_000},
    {"id": 12, "name": "😇 Святит", "hp": 500_000_000, "reward": 50_000_000_000, "hit_reward": 500_000_000, "top1_reward": 15_000_000_000},
    {"id": 13, "name": "👑 Королит", "hp": 1_000_000_000, "reward": 100_000_000_000, "hit_reward": 1_000_000_000, "top1_reward": 30_000_000_000},
    {"id": 14, "name": "∞ Бесконечный", "hp": 2_500_000_000, "reward": 250_000_000_000, "hit_reward": 2_500_000_000, "top1_reward": 75_000_000_000},
    {"id": 15, "name": "🌀 Абсолют", "hp": 10_000_000_000, "reward": 1_000_000_000_000, "hit_reward": 10_000_000_000, "top1_reward": 300_000_000_000},
]

# 🎰 КАЗИНО ИГРЫ (13 видов)
CASINO_GAMES: List[Dict[str, Any]] = [
    {"id": 1, "name": "🎡 Рулетка", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 350_000_000},
    {"id": 2, "name": "🎰 Слоты", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000},
    {"id": 3, "name": "🎲 Кости", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 20_000_000},
    {"id": 4, "name": "🃏 Блэкджек", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 25_000_000},
    {"id": 5, "name": "⚡ Краш", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000},
    {"id": 6, "name": "🎯 Угадай число", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 25_000_000},
    {"id": 7, "name": "🪙 Орел/Решка", "min_bet": 5_000, "max_bet": 5_000_000, "max_win": 10_000_000},
    {"id": 8, "name": "🎰 Покер", "min_bet": 50_000, "max_bet": 50_000_000, "max_win": 100_000_000},
    {"id": 9, "name": "🎰 Баккара", "min_bet": 20_000, "max_bet": 20_000_000, "max_win": 39_000_000},
    {"id": 10, "name": "🎲 Крэпс", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 20_000_000},
    {"id": 11, "name": "🎡 Колесо", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000},
    {"id": 12, "name": "🎯 Кено", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 500_000_000},
    {"id": 13, "name": "🏇 Скачки", "min_bet": 10_000, "max_bet": 10_000_000, "max_win": 50_000_000},
]

# 🎁 ДОНАТ НАБОРЫ
DONATE_PACKS: List[Dict[str, Any]] = [
    # Базовые (50-1000 РУБ)
    {"id": 1, "name": "🎁 Стартовый", "price_rub": 50, "coins": 500_000, "diamonds": 500, "items": ["energy_potion_small:5"]},
    {"id": 2, "name": "⛏️ Шахтерский", "price_rub": 100, "coins": 1_000_000, "diamonds": 1_000, "items": ["stone:1000", "iron:500"]},
    {"id": 3, "name": "⚔️ Воинский", "price_rub": 150, "coins": 2_000_000, "diamonds": 2_000, "items": ["sword_iron:1", "shield_iron:1"]},
    {"id": 4, "name": "🔮 Магический", "price_rub": 200, "coins": 3_000_000, "diamonds": 3_000, "items": ["magic_potion:10"]},
    {"id": 5, "name": "💎 Алмазный", "price_rub": 500, "coins": 10_000_000, "diamonds": 10_000, "items": ["diamond:100"]},
    {"id": 6, "name": "🌟 Легендарный", "price_rub": 1_000, "coins": 25_000_000, "diamonds": 25_000, "items": ["sword_legendary:1", "case_legendary:10"]},
    # VIP (1500-25000 РУБ)
    {"id": 7, "name": "👑 VIP 1 месяц", "price_rub": 1_500, "vip_level": 5, "vip_days": 30, "coins": 5_000_000, "diamonds": 5_000},
    {"id": 8, "name": "👑 VIP 3 месяца", "price_rub": 4_000, "vip_level": 8, "vip_days": 90, "coins": 20_000_000, "diamonds": 20_000},
    {"id": 9, "name": "👑 VIP 6 месяцев", "price_rub": 7_000, "vip_level": 10, "vip_days": 180, "coins": 50_000_000, "diamonds": 50_000},
    {"id": 10, "name": "👑 VIP 1 год", "price_rub": 10_000, "vip_level": 12, "vip_days": 365, "coins": 100_000_000, "diamonds": 100_000},
    {"id": 11, "name": "👑 VIP навсегда", "price_rub": 25_000, "vip_level": 15, "vip_days": 99999, "coins": 500_000_000, "diamonds": 500_000},
    # Премиум (15000-100000 РУБ)
    {"id": 12, "name": "🏆 Мега набор", "price_rub": 15_000, "vip_level": 10, "coins": 100_000_000, "diamonds": 100_000, "items": ["case_legendary:5", "business_factory:3"]},
    {"id": 13, "name": "💀 Бессмертный", "price_rub": 25_000, "vip_level": 15, "coins": 500_000_000, "diamonds": 500_000, "items": ["case_legendary:10", "business_corp:5"]},
    {"id": 14, "name": "🌌 Космический", "price_rub": 50_000, "vip_level": 20, "coins": 2_500_000_000, "diamonds": 2_500_000, "items": ["case_cosmic:25", "business_all:1"]},
    {"id": 15, "name": "👑 Имперский", "price_rub": 75_000, "vip_level": 25, "coins": 10_000_000_000, "diamonds": 10_000_000, "items": ["case_divine:50", "weapon_all:1"]},
    {"id": 16, "name": "🌀 Абсолютный", "price_rub": 100_000, "vip_level": 30, "coins": 100_000_000_000, "diamonds": 100_000_000, "items": ["case_absolute:100", "all_items:1"]},
]

# 🏪 МАГАЗИН
SHOP_ITEMS = {
    "potions": [
        {"id": "potion_energy_small", "name": "⚡ Малое зелье энергии", "price": 10_000, "effect": "+100 энергии"},
        {"id": "potion_energy_medium", "name": "⚡ Среднее зелье энергии", "price": 25_000, "effect": "+250 энергии"},
        {"id": "potion_energy_large", "name": "⚡ Большое зелье энергии", "price": 50_000, "effect": "+500 энергии"},
        {"id": "potion_energy_mega", "name": "⚡ Мега зелье энергии", "price": 100_000, "effect": "+1000 энергии"},
        {"id": "potion_energy_titan", "name": "⚡ Титан зелье энергии", "price": 250_000, "effect": "+2500 энергии"},
        {"id": "potion_energy_divine", "name": "⚡ Божественное зелье", "price": 1_000_000, "effect": "+10000 энергии"},
        {"id": "potion_strength", "name": "💪 Зелье силы", "price": 100_000, "effect": "+100% атаки (1 час)"},
        {"id": "potion_defense", "name": "🛡️ Зелье защиты", "price": 100_000, "effect": "+100% защиты (1 час)"},
        {"id": "potion_luck", "name": "🍀 Зелье удачи", "price": 250_000, "effect": "+200% к добыче (1 час)"},
        {"id": "potion_xp", "name": "📚 Зелье опыта", "price": 500_000, "effect": "+300% опыта (1 час)"},
    ],
    "cases": [
        {"id": "case_common", "name": "📦 Обычный кейс", "price": 500_000, "legend_chance": 1, "max_reward": 10_000_000},
        {"id": "case_rare", "name": "🔮 Редкий кейс", "price": 2_500_000, "legend_chance": 5, "max_reward": 50_000_000},
        {"id": "case_epic", "name": "💎 Эпический кейс", "price": 10_000_000, "legend_chance": 15, "max_reward": 250_000_000},
        {"id": "case_legendary", "name": "🌟 Легендарный кейс", "price": 50_000_000, "legend_chance": 30, "max_reward": 1_000_000_000},
        {"id": "case_divine", "name": "👑 Божественный кейс", "price": 250_000_000, "legend_chance": 50, "max_reward": 10_000_000_000},
        {"id": "case_cosmic", "name": "🌌 Космический кейс", "price": 1_000_000_000, "legend_chance": 75, "max_reward": 100_000_000_000},
        {"id": "case_absolute", "name": "∞ Абсолютный кейс", "price": 10_000_000_000, "legend_chance": 100, "max_reward": 1_000_000_000_000},
    ],
    "businesses": [
        {"id": "biz_shop", "name": "🏪 Маленький магазин", "price": 1_000_000, "income_per_hour": 100_000},
        {"id": "biz_restaurant", "name": "🏭 Ресторан", "price": 5_000_000, "income_per_hour": 500_000},
        {"id": "biz_factory", "name": "🏭 Завод", "price": 25_000_000, "income_per_hour": 2_500_000},
        {"id": "biz_corp", "name": "🏢 Корпорация", "price": 100_000_000, "income_per_hour": 10_000_000},
        {"id": "biz_megacorp", "name": "🏰 Мегакорпорация", "price": 500_000_000, "income_per_hour": 50_000_000},
        {"id": "biz_empire", "name": "👑 Империя", "price": 2_500_000_000, "income_per_hour": 250_000_000},
        {"id": "biz_galaxy", "name": "🌌 Галактика", "price": 10_000_000_000, "income_per_hour": 1_000_000_000},
        {"id": "biz_universe", "name": "∞ Вселенная", "price": 50_000_000_000, "income_per_hour": 5_000_000_000},
    ],
}

# 🐉 ПИТОМЦЫ (30 видов)
PETS: List[Dict[str, Any]] = [
    {"id": 1, "name": "🐶 Щенок", "rarity": "common", "bonus_type": "coins", "bonus_value": 5},
    {"id": 2, "name": "🐱 Котенок", "rarity": "common", "bonus_type": "energy", "bonus_value": 5},
    {"id": 3, "name": "🐰 Кролик", "rarity": "common", "bonus_type": "xp", "bonus_value": 5},
    {"id": 4, "name": "🦊 Лис", "rarity": "uncommon", "bonus_type": "coins", "bonus_value": 10},
    {"id": 5, "name": "🦝 Енот", "rarity": "uncommon", "bonus_type": "mine", "bonus_value": 10},
    {"id": 6, "name": "🦉 Сова", "rarity": "uncommon", "bonus_type": "xp", "bonus_value": 10},
    {"id": 7, "name": "🦅 Орел", "rarity": "rare", "bonus_type": "work", "bonus_value": 15},
    {"id": 8, "name": "🦁 Лев", "rarity": "rare", "bonus_type": "boss", "bonus_value": 15},
    {"id": 9, "name": "🐯 Тигр", "rarity": "rare", "bonus_type": "pvp", "bonus_value": 15},
    {"id": 10, "name": "🐻 Медведь", "rarity": "epic", "bonus_type": "defense", "bonus_value": 20},
    {"id": 11, "name": "🐺 Волк", "rarity": "epic", "bonus_type": "attack", "bonus_value": 20},
    {"id": 12, "name": "🦄 Единорог", "rarity": "epic", "bonus_type": "luck", "bonus_value": 20},
    {"id": 13, "name": "🐲 Детеныш дракона", "rarity": "legendary", "bonus_type": "all", "bonus_value": 25},
    {"id": 14, "name": "🔥 Феникс", "rarity": "legendary", "bonus_type": "rebirth", "bonus_value": 25},
    {"id": 15, "name": "🌟 Звездный волк", "rarity": "legendary", "bonus_type": "cosmic", "bonus_value": 25},
    {"id": 16, "name": "🌙 Лунный кот", "rarity": "mythic", "bonus_type": "night", "bonus_value": 30},
    {"id": 17, "name": "☀️ Солнечный лев", "rarity": "mythic", "bonus_type": "day", "bonus_value": 30},
    {"id": 18, "name": "⚡ Грозовой дух", "rarity": "mythic", "bonus_type": "storm", "bonus_value": 30},
    {"id": 19, "name": "❄️ Ледяной дракон", "rarity": "divine", "bonus_type": "ice", "bonus_value": 40},
    {"id": 20, "name": "🔥 Огненный феникс", "rarity": "divine", "bonus_type": "fire", "bonus_value": 40},
    {"id": 21, "name": "🌊 Водный змей", "rarity": "divine", "bonus_type": "water", "bonus_value": 40},
    {"id": 22, "name": "🌍 Земледробитель", "rarity": "divine", "bonus_type": "earth", "bonus_value": 40},
    {"id": 23, "name": "💫 Космический странник", "rarity": "absolute", "bonus_type": "space", "bonus_value": 50},
    {"id": 24, "name": "🌀 Хранитель времени", "rarity": "absolute", "bonus_type": "time", "bonus_value": 50},
    {"id": 25, "name": "✨ Творец реальности", "rarity": "absolute", "bonus_type": "reality", "bonus_value": 50},
    {"id": 26, "name": "👁️ Всевидящее око", "rarity": "creator", "bonus_type": "vision", "bonus_value": 75},
    {"id": 27, "name": "∞ Бесконечный дух", "rarity": "creator", "bonus_type": "infinity", "bonus_value": 75},
    {"id": 28, "name": "🌀 Абсолютная сущность", "rarity": "creator", "bonus_type": "absolute", "bonus_value": 75},
    {"id": 29, "name": "🌌 Повелитель мультивселенной", "rarity": "supreme", "bonus_type": "multiverse", "bonus_value": 100},
    {"id": 30, "name": "👑 Создатель всего", "rarity": "supreme", "bonus_type": "creation", "bonus_value": 100},
]

# ✨ РУНЫ (25 видов)
RUNES: List[Dict[str, Any]] = [
    {"id": 1, "name": "🔹 Руна силы", "type": "attack", "value": 5},
    {"id": 2, "name": "🛡️ Руна защиты", "type": "defense", "value": 5},
    {"id": 3, "name": "⚡ Руна энергии", "type": "energy", "value": 10},
    {"id": 4, "name": "💰 Руна богатства", "type": "coins", "value": 10},
    {"id": 5, "name": "📚 Руна опыта", "type": "xp", "value": 10},
    {"id": 6, "name": "🍀 Руна удачи", "type": "luck", "value": 5},
    {"id": 7, "name": "⛏️ Руна шахтера", "type": "mine", "value": 15},
    {"id": 8, "name": "💼 Руна работника", "type": "work", "value": 15},
    {"id": 9, "name": "⚔️ Руна воина", "type": "pvp", "value": 20},
    {"id": 10, "name": "👹 Руна охотника", "type": "boss", "value": 20},
    {"id": 11, "name": "🔥 Руна огня", "type": "element_fire", "value": 25},
    {"id": 12, "name": "❄️ Руна льда", "type": "element_ice", "value": 25},
    {"id": 13, "name": "⚡ Руна молнии", "type": "element_lightning", "value": 25},
    {"id": 14, "name": "🌊 Руна воды", "type": "element_water", "value": 25},
    {"id": 15, "name": "🌍 Руна земли", "type": "element_earth", "value": 25},
    {"id": 16, "name": "🌟 Руна света", "type": "element_light", "value": 30},
    {"id": 17, "name": "🌑 Руна тьмы", "type": "element_dark", "value": 30},
    {"id": 18, "name": "💫 Руна космоса", "type": "cosmic", "value": 40},
    {"id": 19, "name": "⏳ Руна времени", "type": "time", "value": 40},
    {"id": 20, "name": "🌀 Руна хаоса", "type": "chaos", "value": 50},
    {"id": 21, "name": "✨ Руна порядка", "type": "order", "value": 50},
    {"id": 22, "name": "∞ Руна бесконечности", "type": "infinity", "value": 75},
    {"id": 23, "name": "👁️ Руна прозрения", "type": "vision", "value": 75},
    {"id": 24, "name": "🔮 Руна магии", "type": "magic", "value": 100},
    {"id": 25, "name": "👑 Руна создателя", "type": "creation", "value": 150},
]

# 🏆 ДОСТИЖЕНИЯ (200+ категорий)
ACHIEVEMENTS_CATEGORIES = [
    "first_steps", "miner", "worker", "rich", "vip_master", "boss_slayer",
    "casino_lucky", "collector", "trader", "clan_leader", "pet_master",
    "rune_collector", "pvp_champion", "daily_player", "weekly_warrior",
    "monthly_legend", "yearly_immortal", "donator", "referral_king",
    "craftsman", "merchant", "investor", "explorer", "secret_finder"
]

# 📋 КВЕСТЫ
QUEST_TYPES = ["daily", "weekly", "seasonal", "story", "event", "special"]

# НАСТРОЙКИ ИГРЫ
GAME_SETTINGS = {
    "start_coins": 1_000_000,
    "start_energy": 100,
    "max_energy": 5_000_000,
    "energy_regen_per_min": 1,
    "mine_cooldown": 10,  # секунд
    "work_cooldown": 300,  # секунд (5 минут)
    "boss_respawn_time": 3600,  # секунд (1 час)
    "daily_bonus_time": 86400,  # секунд (24 часа)
    "casino_spin_cooldown": 5,  # секунд
    "pvp_battle_cooldown": 60,  # секунд
    "clan_create_cost": 100_000_000,
    "marriage_cost": 10_000_000,
    "marriage_income_bonus": 0.25,  # 25%
    "auction_commission": 0.05,  # 5%
    "max_friends": 100,
    "max_clan_members": 50,
    "max_pets": 10,
    "max_runes_equipped": 5,
}

# ЦВЕТА ДЛЯ ОФОРМЛЕНИЯ (ANSI коды для консоли, для TG используется HTML/Markdown)
COLORS = {
    "reset": "\033[0m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "gold": "\033[38;5;226m",
    "diamond": "\033[38;5;51m",
}

# СЛОВАРЬ ДЛЯ ФОРМАТИРОВАНИЯ ЧИСЕЛ
def format_number(num: int) -> str:
    """Форматирует большие числа в читаемый вид (1K, 1M, 1B, 1T)"""
    if num >= 1_000_000_000_000:
        return f"{num / 1_000_000_000_000:.2f}T"
    elif num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"{num / 1_000_000:.2f}M"
    elif num >= 1_000:
        return f"{num / 1_000:.2f}K"
    else:
        return str(num)

def format_money(num: int) -> str:
    """Форматирует деньги с разделителями тысяч"""
    return f"{num:,}".replace(",", " ")

print(f"✅ Конфигурация {BOT_NAME} загружена!")
print(f"👑 VIP уровней: {len(VIP_LEVELS)}")
print(f"⛏️ Ресурсов шахты: {len(MINE_RESOURCES)}")
print(f"💼 Профессий: {len(PROFESSIONS)}")
print(f"🗡️ Уровней меча: {len(SWORDS)}")
print(f"👹 Боссов: {len(BOSSES)}")
print(f"🎰 Игр казино: {len(CASINO_GAMES)}")
print(f"🎁 Донат наборов: {len(DONATE_PACKS)}")
print(f"🐉 Питомцев: {len(PETS)}")
print(f"✨ Рун: {len(RUNES)}")
