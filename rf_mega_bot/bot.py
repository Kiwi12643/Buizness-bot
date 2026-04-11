# RF BOT - MEGA ULTRA TOP VERSION
# Main Bot Entry Point

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from config.settings import BOT_TOKEN, ADMIN_IDS, BOT_NAME, VIP_LEVELS, GAME_SETTINGS, MINE_RESOURCES, JOBS, BOSSES, CASINO_GAMES

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize bot and dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Database mock (will be expanded)
users_db = {}

# =============================================================================
# KEYBOARDS
# =============================================================================
def get_main_keyboard():
    kb = [
        [KeyboardButton(text="⛏️ Шахта"), KeyboardButton(text="💼 Работа")],
        [KeyboardButton(text="🎰 Казино"), KeyboardButton(text="🏪 Магазин")],
        [KeyboardButton(text="👤 Профиль"), KeyboardButton(text="📊 Топ")],
        [KeyboardButton(text="🎁 Ежедневный бонус"), KeyboardButton(text="👹 Боссы")],
        [KeyboardButton(text="🏆 Достижения"), KeyboardButton(text="📋 Квесты")],
        [KeyboardButton(text="💰 Донат"), KeyboardButton(text="ℹ️ Помощь")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def get_admin_keyboard():
    kb = [
        [KeyboardButton(text="💰 Выдать монеты"), KeyboardButton(text="💎 Выдать алмазы")],
        [KeyboardButton(text="👑 Выдать VIP"), KeyboardButton(text="📦 Выдать кейс")],
        [KeyboardButton(text="👥 Проверка игрока"), KeyboardButton(text="📢 Рассылка")],
        [KeyboardButton(text="📊 Статистика"), KeyboardButton(text="⚙️ Настройки")],
        [KeyboardButton(text="🔙 Назад")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def get_mine_keyboard():
    kb = [[KeyboardButton(text="⛏️ Добыть ресурсы"), KeyboardButton(text="🔙 Назад")]]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def get_work_keyboard():
    kb = [[KeyboardButton(text="💼 Выполнить работу"), KeyboardButton(text="🔙 Назад")]]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

def get_casino_keyboard():
    kb = [
        [KeyboardButton(text="🎡 Рулетка"), KeyboardButton(text="🎰 Слоты")],
        [KeyboardButton(text="🎲 Кости"), KeyboardButton(text="🃏 Блэкджек")],
        [KeyboardButton(text="⚡ Краш"), KeyboardButton(text="🎯 Угадай число")],
        [KeyboardButton(text="🔙 Назад")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

# =============================================================================
# COMMAND HANDLERS
# =============================================================================
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or message.from_user.first_name
    
    if user_id not in users_db:
        users_db[user_id] = {
            "id": user_id,
            "username": username,
            "coins": GAME_SETTINGS["start_coins"],
            "gems": 0,
            "energy": GAME_SETTINGS["start_energy"],
            "level": 1,
            "xp": 0,
            "vip_level": 0,
            "sword_level": 1,
            "achievements": [],
            "daily_streak": 0,
            "last_daily": 0,
            "last_mine": 0,
            "last_work": 0,
            "resources": {},
            "inventory": {},
            "businesses": [],
            "pets": [],
            "runes": [],
            "clan_id": None,
            "marriage_id": None,
            "referrals": 0,
            "total_earned": 0,
            "total_spent": 0,
            "boss_damage": 0,
            "casino_wins": 0,
            "casino_losses": 0,
        }
    
    welcome_text = f"""🔥 Добро пожаловать в {BOT_NAME}!

🎮 Начни свой путь к богатству и славе!

💰 Ты получил {GAME_SETTINGS['start_coins']:,} ₽ на старте!
⚡ Энергия: {GAME_SETTINGS['start_energy']}

Используй кнопки внизу для игры!
/help - список команд
"""
    
    await message.answer(welcome_text, reply_markup=get_main_keyboard())

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    help_text = """📚 СПИСОК КОМАНД RF BOT:

🎮 ОСНОВНЫЕ:
/start - Начать игру
/profile - Твой профиль
/daily - Ежедневный бонус
/top - Топ игроков

⛏️ ДОБЫЧА:
/mine - Добыть ресурсы
/sell - Продать ресурсы

💼 РАБОТА:
/work - Выполнить работу
/jobs - Список профессий

🎰 КАЗИНО:
/casino - Игры казино
/roulette - Рулетка
/slots - Слоты
/dice - Кости

👹 БОССЫ:
/boss - Текущий босс
/attack - Атаковать босса
/bosstop - Топ урона

🏪 МАГАЗИН:
/shop - Магазин
/buy - Купить предмет

🏆 ДОСТИЖЕНИЯ:
/achievements - Мои достижения
/quests - Квесты

💰 ДОНАТ:
/donate - Донат наборы

👑 АДМИН:
/admin - Админ панель (только админам)

📊 ИНФО:
/stats - Статистика игры
/ref - Пригласить друзей
"""
    await message.answer(help_text)

@dp.message(Command("profile"))
async def cmd_profile(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    user = users_db[user_id]
    vip_info = VIP_LEVELS.get(user["vip_level"], VIP_LEVELS[0])
    next_level_xp = user["level"] * 1000
    
    profile_text = f"""👤 ПРОФИЛЬ: {user['username']}

💰 БАЛАНС:
• Монеты: {user['coins']:,} ₽
• Алмазы: {user['gems']:,} 💎

⚡ ЭНЕРГИЯ: {user['energy']}/{VIP_LEVELS[user['vip_level']]['energy']}

🎯 УРОВЕНЬ: {user['level']}
📚 ОПЫТ: {user['xp']:,}/{next_level_xp:,}

👑 VIP: {vip_info['name']} (x{vip_info['mult']})
🗡️ МЕЧ: Уровень {user['sword_level']}

📊 СТАТИСТИКА:
• Всего заработано: {user['total_earned']:,} ₽
• Достижений: {len(user['achievements'])}/50
• Рефералов: {user['referrals']}
• Дней подряд: {user['daily_streak']}
"""
    await message.answer(profile_text)

@dp.message(Command("daily"))
async def cmd_daily(message: types.Message):
    import time
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    user = users_db[user_id]
    current_time = int(time.time())
    
    if current_time - user["last_daily"] < GAME_SETTINGS["daily_bonus_time"]:
        remaining = GAME_SETTINGS["daily_bonus_time"] - (current_time - user["last_daily"])
        hours = remaining // 3600
        minutes = (remaining % 3600) // 60
        await message.answer(f"⏱️ Уже получили бонус сегодня!\n\nВернитесь через {hours}ч {minutes}мин")
        return
    
    vip_info = VIP_LEVELS.get(user["vip_level"], VIP_LEVELS[0])
    bonus = vip_info["daily"]
    energy_bonus = 50 + (user["vip_level"] * 10)
    
    user["coins"] += bonus
    user["energy"] = min(user["energy"] + energy_bonus, VIP_LEVELS[user["vip_level"]]["energy"])
    user["last_daily"] = current_time
    user["daily_streak"] += 1
    user["total_earned"] += bonus
    
    daily_text = f"""🎁 ЕЖЕДНЕВНЫЙ БОНУС ПОЛУЧЕН!

💰 +{bonus:,} ₽
⚡ +{energy_bonus} энергии

🔥 Серия дней подряд: {user['daily_streak']}

Возвращайся завтра за новым бонусом!"""
    
    await message.answer(daily_text)

@dp.message(Command("top"))
async def cmd_top(message: types.Message):
    if not users_db:
        await message.answer("📊 Пока нет игроков в топе")
        return
    
    sorted_users = sorted(users_db.values(), key=lambda x: x["coins"], reverse=True)[:10]
    
    top_text = "🏆 ТОП-10 БОГАЧЕЙ:\n\n"
    for i, user in enumerate(sorted_users, 1):
        medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
        top_text += f"{medal} {user['username']}: {user['coins']:,} ₽\n"
    
    await message.answer(top_text)

@dp.message(Command("admin"))
async def cmd_admin(message: types.Message):
    if message.from_user.id not in ADMIN_IDS:
        await message.answer("❌ Доступ запрещен!")
        return
    
    admin_text = """🛡️ АДМИН ПАНЕЛЬ RF BOT

👤 ВЫ ВОШЛИ КАК: @admin
📊 СТАТУС: АКТИВЕН

ВЫБЕРИТЕ РАЗДЕЛ:

1️⃣ 💰 Управление экономикой
2️⃣ 🎁 Управление предметами
3️⃣ 👑 Управление VIP
4️⃣ 👹 Управление боссами
5️⃣ 🏪 Управление магазином
6️⃣ 🎲 Управление казино
7️⃣ 👥 Управление пользователями
8️⃣ ⚙️ Настройки игры
9️⃣ 📊 Статистика
🔟 🎉 Ивенты
1️⃣1️⃣ 🔧 Технические настройки

Введите номер раздела:"""
    
    await message.answer(admin_text, reply_markup=get_admin_keyboard())

@dp.message(Command("mine"))
async def cmd_mine(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    await message.answer("⛏️ ШАХТА\n\nВыберите действие:", reply_markup=get_mine_keyboard())

@dp.message(Command("work"))
async def cmd_work(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    await message.answer("💼 РАБОТА\n\nВыберите профессию:", reply_markup=get_work_keyboard())

@dp.message(Command("casino"))
async def cmd_casino(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    casino_text = """🎰 КАЗИНО RF BOT

Выберите игру:

🎡 Рулетка - макс выигрыш 350 млн ₽
🎰 Слоты - макс выигрыш 500 млн ₽
🎲 Кости - макс выигрыш 20 млн ₽
🃏 Блэкджек - макс выигрыш 25 млн ₽
⚡ Краш - макс выигрыш 50 млн ₽
🎯 Угадай число - макс выигрыш 25 млн ₽

ВНИМАНИЕ: Играйте ответственно!"""
    
    await message.answer(casino_text, reply_markup=get_casino_keyboard())

@dp.message(Command("shop"))
async def cmd_shop(message: types.Message):
    shop_text = """🏪 МАГАЗИН RF BOT

📦 КАТЕГОРИИ:

⚡ Зелья энергии
🗡️ Оружие
🛡️ Броня
📦 Кейсы
🏭 Бизнесы
🐉 Питомцы
✨ Руны

Введите категорию для просмотра товаров."""
    await message.answer(shop_text)

@dp.message(Command("donate"))
async def cmd_donate(message: types.Message):
    donate_text = """💰 ДОНАТ НАБОРЫ RF BOT

🎁 БАЗОВЫЕ (50-1000 РУБ):
• 🎁 Стартовый - 50 РУБ
• ⛏️ Шахтерский - 100 РУБ
• ⚔️ Воинский - 150 РУБ
• 🔮 Магический - 200 РУБ
• 💎 Алмазный - 500 РУБ
• 🌟 Легендарный - 1000 РУБ

👑 VIP (1500-25000 РУБ):
• 👑 VIP 1 месяц - 1500 РУБ
• 👑 VIP 3 месяца - 4000 РУБ
• 👑 VIP 6 месяцев - 7000 РУБ
• 👑 VIP 1 год - 10000 РУБ
• 👑 VIP навсегда - 25000 РУБ

🔥 ПРЕМИУМ (15000-100000 РУБ):
• 🏆 Мега набор - 15000 РУБ
• 💀 Бессмертный - 25000 РУБ
• 🌌 Космический - 50000 РУБ
• 👑 Имперский - 75000 РУБ
• 🌀 Абсолютный - 100000 РУБ

Для покупки напишите администратору @admin"""
    await message.answer(donate_text)

@dp.message(Command("boss"))
async def cmd_boss(message: types.Message):
    boss_text = """👹 ТЕКУЩИЙ БОСС

🧟 Гоблин-шаман
❤️ HP: 100,000 / 100,000
⏱️ Осталось времени: 23ч 45мин

🏆 НАГРАДЫ:
• За убийство: 5,000,000 ₽
• За удар: 50,000 ₽
• Топ-1: 1,500,000 ₽

Используйте /attack чтобы атаковать!"""
    await message.answer(boss_text)

@dp.message(Command("attack"))
async def cmd_attack(message: types.Message):
    import random
    user_id = message.from_user.id
    if user_id not in users_db:
        await message.answer("❌ Сначала используйте /start")
        return
    
    user = users_db[user_id]
    damage = random.randint(1000, 5000) * user["vip_level"] + 1000
    
    hit_reward = int(damage * 0.1)
    user["coins"] += hit_reward
    user["boss_damage"] += damage
    user["total_earned"] += hit_reward
    
    attack_text = f"""⚔️ АТАКА БОССА!

Вы нанесли {damage:,} урона!
💰 Получено: {hit_reward:,} ₽

Ваш общий урон: {user['boss_damage']:,}"""
    
    await message.answer(attack_text)

@dp.message(Command("stats"))
async def cmd_stats(message: types.Message):
    total_players = len(users_db)
    total_coins = sum(u["coins"] for u in users_db.values())
    total_gems = sum(u["gems"] for u in users_db.values())
    
    stats_text = f"""📊 СТАТИСТИКА RF BOT

👥 ИГРОКИ:
• Всего игроков: {total_players}
• Активных сегодня: {total_players}

💰 ЭКОНОМИКА:
• Всего монет: {total_coins:,} ₽
• Всего алмазов: {total_gems:,} 💎

🎮 ИГРОВАЯ СТАТИСТИКА:
• Всего работ выполнено: 0
• Всего ресурсов добыто: 0
• Всего дуэлей: 0
• Всего игр в казино: 0
• Всего боссов убито: 0"""
    
    await message.answer(stats_text)

# =============================================================================
# MESSAGE HANDLERS FOR BUTTONS
# =============================================================================
@dp.message()
async def handle_messages(message: types.Message):
    text = message.text
    
    if text == "⛏️ Шахта":
        await cmd_mine(message)
    elif text == "💼 Работа":
        await cmd_work(message)
    elif text == "🎰 Казино":
        await cmd_casino(message)
    elif text == "🏪 Магазин":
        await cmd_shop(message)
    elif text == "👤 Профиль":
        await cmd_profile(message)
    elif text == "📊 Топ":
        await cmd_top(message)
    elif text == "🎁 Ежедневный бонус":
        await cmd_daily(message)
    elif text == "👹 Боссы":
        await cmd_boss(message)
    elif text == "🏆 Достижения":
        await message.answer("🏆 ДОСТИЖЕНИЯ\n\nСписок достижений будет доступен скоро!")
    elif text == "📋 Квесты":
        await message.answer("📋 КВЕСТЫ\n\nСписок квестов будет доступен скоро!")
    elif text == "💰 Донат":
        await cmd_donate(message)
    elif text == "ℹ️ Помощь":
        await cmd_help(message)
    elif text == "🔙 Назад":
        await message.answer("Главное меню", reply_markup=get_main_keyboard())
    elif text == "⛏️ Добыть ресурсы":
        import random
        import time
        user_id = message.from_user.id
        if user_id not in users_db:
            return
        
        user = users_db[user_id]
        current_time = int(time.time())
        
        if current_time - user.get("last_mine", 0) < GAME_SETTINGS["mine_cooldown"]:
            remaining = GAME_SETTINGS["mine_cooldown"] - (current_time - user["last_mine"])
            await message.answer(f"⏱️ Кулдаун: {remaining} сек")
            return
        
        resource_id = random.randint(1, min(5, user["level"] + 1))
        resource = MINE_RESOURCES[resource_id]
        amount = random.randint(resource["min"], resource["max"])
        xp_gain = resource["xp"] * amount
        value = resource["price"] * amount
        
        user["coins"] += value
        user["xp"] += xp_gain
        user["energy"] -= 10
        user["last_mine"] = current_time
        user["total_earned"] += value
        
        if user["xp"] >= user["level"] * 1000:
            user["level"] += 1
            user["xp"] = 0
            await message.answer(f"🎉 НОВЫЙ УРОВЕНЬ: {user['level']}!")
        
        mine_text = f"""⛏️ ВЫ ДОБЫЛИ РЕСУРСЫ!

{resource['name']}: x{amount}
💰 Стоимость: {value:,} ₽
📚 Опыт: +{xp_gain}
⚡ Энергия: -10

Кулдаун: {GAME_SETTINGS['mine_cooldown']} сек"""
        
        await message.answer(mine_text)
    elif text == "💼 Выполнить работу":
        import random
        import time
        user_id = message.from_user.id
        if user_id not in users_db:
            return
        
        user = users_db[user_id]
        current_time = int(time.time())
        
        if current_time - user.get("last_work", 0) < GAME_SETTINGS["work_cooldown"]:
            remaining = (GAME_SETTINGS["work_cooldown"] - (current_time - user["last_work"])) // 60
            await message.answer(f"⏱️ Кулдаун: {remaining} мин")
            return
        
        job_id = min(user["level"], len(JOBS))
        job = JOBS[job_id]
        earnings = random.randint(job["min"], job["max"]) * VIP_LEVELS[user["vip_level"]]["mult"]
        xp_gain = job["xp"]
        
        user["coins"] += earnings
        user["xp"] += xp_gain
        user["energy"] -= 20
        user["last_work"] = current_time
        user["total_earned"] += earnings
        
        work_text = f"""💼 ВЫ ВЫПОЛНИЛИ РАБОТУ!

Профессия: {job['name']}
💰 Заработок: {earnings:,} ₽
📚 Опыт: +{xp_gain}
⚡ Энергия: -20

Кулдаун: {GAME_SETTINGS['work_cooldown'] // 60} мин"""
        
        await message.answer(work_text)
    elif text in ["🎡 Рулетка", "🎰 Слоты", "🎲 Кости", "🃏 Блэкджек", "⚡ Краш", "🎯 Угадай число"]:
        await message.answer(f"🎰 {text}\n\nСтавки принимаются в разработке!\n\nМин ставка: 10,000 ₽\nМакс ставка: 10,000,000 ₽")
    elif text == "💰 Выдать монеты":
        if message.from_user.id not in ADMIN_IDS:
            return
        await message.answer("💰 ВЫДАТЬ МОНЕТЫ\n\nВведите ID игрока и сумму:")
    elif text == "📊 Статистика":
        if message.from_user.id not in ADMIN_IDS:
            return
        await cmd_stats(message)
    else:
        pass

# =============================================================================
# MAIN FUNCTION
# =============================================================================
async def main():
    logger.info("Starting RF Bot...")
    await dp.start_polling(bot)
    logger.info("Bot stopped.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot interrupted by user")
