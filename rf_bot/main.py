# RF BOT - ГЛАВНЫЙ ФАЙЛ ЗАПУСКА

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from config.settings import (
    BOT_TOKEN, ADMIN_IDS, BOT_NAME, STARTING_BALANCE, 
    VIP_LEVELS, MINE_RESOURCES, PROFESSIONS, GAME_SETTINGS
)
from core.database import Database, User
from datetime import datetime

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Инициализация базы данных
db = Database("sqlite+aiosqlite:///rf_bot.db")

# ============================================================================
# КЛАВИАТУРЫ
# ============================================================================

def get_main_keyboard():
    keyboard = [
        [
            KeyboardButton(text="⛏️ Шахта"),
            KeyboardButton(text="💼 Работа"),
        ],
        [
            KeyboardButton(text="🗡️ Меч"),
            KeyboardButton(text="👹 Боссы"),
        ],
        [
            KeyboardButton(text="🎰 Казино"),
            KeyboardButton(text="🏪 Магазин"),
        ],
        [
            KeyboardButton(text="📊 Профиль"),
            KeyboardButton(text="🏆 Топ"),
        ],
        [
            KeyboardButton(text="🎁 Ежедневный бонус"),
            KeyboardButton(text="🐉 Питомцы"),
        ],
        [
            KeyboardButton(text="🏆 Клан"),
            KeyboardButton(text="💍 Брак"),
        ],
        [
            KeyboardButton(text="📈 Акции"),
            KeyboardButton(text="🪙 Крипта"),
        ],
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

def get_admin_keyboard():
    keyboard = [
        [
            KeyboardButton(text="💰 Выдать монеты"),
            KeyboardButton(text="💎 Выдать алмазы"),
        ],
        [
            KeyboardButton(text="👑 Выдать VIP"),
            KeyboardButton(text="🚫 Бан/Разбан"),
        ],
        [
            KeyboardButton(text="📢 Рассылка"),
            KeyboardButton(text="📊 Статистика"),
        ],
        [
            KeyboardButton(text="⚙️ Настройки игры"),
            KeyboardButton(text="👹 Создать босса"),
        ],
        [
            KeyboardButton(text="🎉 Создать ивент"),
            KeyboardButton(text="🔧 Логи"),
        ],
        [
            KeyboardButton(text="◀️ Назад в меню"),
        ],
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

# ============================================================================
# ФИЛЬТРЫ
# ============================================================================

async def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS

# ============================================================================
# ХЕНДЛЕРЫ - ОСНОВНЫЕ КОМАНДЫ
# ============================================================================

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    user = message.from_user
    
    # Проверка на бан
    async with db.async_session() as session:
        result = await session.execute(
            User.__table__.select().where(User.telegram_id == user.id)
        )
        db_user = result.fetchone()
        
        if db_user and db_user.is_banned:
            await message.answer("❌ Вы забанены!\nПричина: " + str(db_user.ban_reason))
            return
        
        if not db_user:
            # Регистрация нового пользователя
            await db.add_user(
                telegram_id=user.id,
                username=user.username,
                first_name=user.first_name,
                last_name=user.last_name
            )
            
            welcome_text = f"""
🎉 <b>Добро пожаловать в {BOT_NAME}!</b>

👋 Привет, {user.first_name}!

🎁 <b>Твой стартовый бонус:</b>
💰 {STARTING_BALANCE:,} ₽
⚡ 100 энергии

🎮 <b>Что можно делать:</b>
• ⛏️ Добывать ресурсы в шахте
• 💼 Работать и получать зарплату
• 🗡️ Улучшать меч
• 👹 Сражаться с боссами
• 🎰 Играть в казино
• 🏪 Покупать предметы
• 🐉 Собирать питомцев
• 🏆 Вступать в кланы
• 💍 Создавать брак

📊 <b>Твой профиль:</b>
ID: <code>{user.id}</code>
Баланс: {STARTING_BALANCE:,} ₽
VIP: ⭐ Новичок

/start - Начать игру
/help - Помощь
/profile - Твой профиль
"""
            await message.answer(welcome_text, reply_markup=get_main_keyboard(), parse_mode="HTML")
            return
    
    # Если пользователь уже зарегистрирован
    answer_text = f"""
👋 С возвращением, {user.first_name}!

🎮 <b>{BOT_NAME}</b> ждет тебя!

Выбери действие:
"""
    await message.answer(answer_text, reply_markup=get_main_keyboard(), parse_mode="HTML")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Обработчик команды /help"""
    help_text = f"""
📖 <b>ПОМОЩЬ - {BOT_NAME}</b>

<b>🎮 ОСНОВНЫЕ КОМАНДЫ:</b>
/start - Начать игру
/profile - Твой профиль
/mine - Добыча ресурсов
/work - Работа
/sword - Меч
/boss - Боссы
/casino - Казино
/shop - Магазин
/daily - Ежедневный бонус
/top - Топ игроков

<b>🏆 СОЦИАЛЬНЫЕ:</b>
/clan - Клан
/marriage - Брак
/friends - Друзья

<b>📈 ЭКОНОМИКА:</b>
/stocks - Акции
/crypto - Криптовалюты
/auction - Аукцион

<b>👑 АДМИН КОМАНДЫ:</b>
/admin - Админ панель

<b>ℹ️ ИНФОРМАЦИЯ:</b>
• Энергия восстанавливается со временем
• VIP дает множители к доходу
• Чем выше уровень шахты, тем ценнее ресурсы
• Убивай боссов вместе с другими игроками

🔗 Поддержи проект: /donate
"""
    await message.answer(help_text, parse_mode="HTML")

@dp.message(Command("profile"))
async def cmd_profile(message: types.Message):
    """Обработчик команды /profile"""
    user = message.from_user
    
    async with db.async_session() as session:
        result = await session.execute(
            User.__table__.select().where(User.telegram_id == user.id)
        )
        db_user = result.fetchone()
        
        if not db_user:
            await message.answer("❌ Сначала используйте /start")
            return
        
        vip_info = VIP_LEVELS.get(db_user.vip_level, {})
        vip_name = vip_info.get("name", "⭐ Новичок")
        vip_mult = vip_info.get("multiplier", 1)
        
        profile_text = f"""
📊 <b>ПРОФИЛЬ ИГРОКА</b>

👤 <b>{user.first_name}</b>
├─ ID: <code>{user.id}</code>
├─ Ник: @{user.username or 'нет'}
└─ В игре с: {db_user.registered_at.strftime('%d.%m.%Y')}

💰 <b>ЭКОНОМИКА:</b>
├─ Баланс: {db_user.balance:,} ₽
├─ Алмазы: {db_user.gems:,} 💎
└─ Донат: {db_user.donate_coins:,} 🪙

📈 <b>ПРОГРЕСС:</b>
├─ Уровень: {db_user.level}
├─ Опыт: {db_user.xp:,}/{db_user.xp_to_next_level:,}
├─ VIP: {vip_name} (x{vip_mult})
└─ Энергия: {db_user.energy}/{db_user.max_energy} ⚡

⚔️ <b>БОЕВЫЕ ХАРАКТЕРИСТИКИ:</b>
├─ Меч: ур. {db_user.sword_level}
├─ Урон: {db_user.sword_damage:,}
└─ Боссов убито: {db_user.bosses_killed}

📊 <b>СТАТИСТИКА:</b>
├─ Работ выполнено: {db_user.work_count}
├─ Ресурсов добыто: {db_user.mine_count}
├─ Заработано: {db_user.total_earned:,} ₽
└─ Потрачено: {db_user.total_spent:,} ₽

🏆 <b>ДОСТИЖЕНИЯ:</b>
└─ Получено: X/Y

/compose - Редактировать профиль
"""
        await message.answer(profile_text, parse_mode="HTML")

@dp.message(Command("admin"))
async def cmd_admin(message: types.Message):
    """Обработчик команды /admin"""
    if not await is_admin(message.from_user.id):
        await message.answer("❌ Доступ запрещен!")
        return
    
    admin_text = f"""
🛡️ <b>АДМИН ПАНЕЛЬ</b>

👤 Вы вошли как: @{message.from_user.username}
📊 Статус: АКТИВЕН

<b>ВЫБЕРИТЕ РАЗДЕЛ:</b>

💰 <b>1. Экономика:</b>
   • Выдать монеты
   • Выдать алмазы
   • Выдать донат-монеты
   • Списать монеты
   • Просмотр экономики

🎁 <b>2. Предметы:</b>
   • Выдать кейс
   • Выдать предмет
   • Создать новый предмет
   • Редактировать предмет
   • Удалить предмет

👑 <b>3. VIP:</b>
   • Выдать VIP
   • Снять VIP
   • Создать VIP уровень
   • Изменить VIP бонусы

👹 <b>4. Боссы:</b>
   • Создать босса
   • Запустить рейд
   • Статистика босса
   • Завершить босса

🏪 <b>5. Магазин:</b>
   • Добавить товар
   • Редактировать товар
   • Удалить товар
   • Создать акцию

🎲 <b>6. Казино:</b>
   • Изменить шансы
   • Изменить множители
   • Создать ивент
   • Заблокировать игру

👥 <b>7. Пользователи:</b>
   • Проверка пользователя
   • Изменить данные
   • Бан/Разбан
   • Рассылка
   • Подарки всем

⚙️ <b>8. Настройки:</b>
   • Стартовый капитал
   • Цены в шахте
   • Кулдауны
   • Режим обслуживания

📊 <b>9. Статистика:</b>
   • Общая статистика
   • Экономическая
   • Игровая
   • Донат статистика
   • Топ-10 игроков

🎉 <b>10. Ивенты:</b>
   • Создать ивент
   • Турнир
   • Праздничный ивент

🔧 <b>11. Технические:</b>
   • Бекап
   • Логи
   • Производительность

Нажмите на кнопку ниже для управления:
"""
    await message.answer(admin_text, reply_markup=get_admin_keyboard(), parse_mode="HTML")

@dp.message(Command("daily"))
async def cmd_daily(message: types.Message):
    """Обработчик команды /daily"""
    user = message.from_user
    
    async with db.async_session() as session:
        result = await session.execute(
            User.__table__.select().where(User.telegram_id == user.id)
        )
        db_user = result.fetchone()
        
        if not db_user:
            await message.answer("❌ Сначала используйте /start")
            return
        
        # Проверка кулдауна
        now = datetime.utcnow()
        if db_user.last_daily:
            delta = now - db_user.last_daily
            if delta.total_seconds() < GAME_SETTINGS["daily_bonus_time"]:
                hours_left = int((GAME_SETTINGS["daily_bonus_time"] - delta.total_seconds()) / 3600)
                await message.answer(f"⏰ Приходите через {hours_left} ч.")
                return
        
        # Выдача бонуса
        vip_bonus = VIP_LEVELS.get(db_user.vip_level, {}).get("daily_bonus", 0)
        
        db_user.balance += vip_bonus
        db_user.last_daily = now
        
        await session.commit()
        
        bonus_text = f"""
🎁 <b>ЕЖЕДНЕВНЫЙ БОНУС ПОЛУЧЕН!</b>

💰 Сумма: {vip_bonus:,} ₽
⭐ Ваш VIP: {VIP_LEVELS.get(db_user.vip_level, {}).get('name', 'Новичок')}

Приходите завтра за новым бонусом!
"""
        await message.answer(bonus_text, parse_mode="HTML")

@dp.message(Command("top"))
async def cmd_top(message: types.Message):
    """Обработчик команды /top"""
    async with db.async_session() as session:
        result = await session.execute(
            User.__table__.select()
            .order_by(User.balance.desc())
            .limit(10)
        )
        top_users = result.fetchall()
        
        if not top_users:
            await message.answer("❌ Пока нет игроков в топе")
            return
        
        top_text = "🏆 <b>ТОП-10 БОГАЧЕЙ</b>\n\n"
        
        for i, user in enumerate(top_users, 1):
            emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            top_text += f"{emoji} <b>{user.first_name}</b> - {user.balance:,} ₽\n"
        
        top_text += "\nПопробуй попасть в топ!"
        
        await message.answer(top_text, parse_mode="HTML")

# ============================================================================
# ОБРАБОТЧИК ТЕКСТОВЫХ СООБЩЕНИЙ (МЕНЮ)
# ============================================================================

@dp.message()
async def handle_menu(message: types.Message):
    """Обработчик кнопок меню"""
    text = message.text
    
    if text == "⛏️ Шахта":
        await message.answer("⛏️ <b>ШАХТА</b>\n\nДобыча ресурсов...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "💼 Работа":
        await message.answer("💼 <b>РАБОТА</b>\n\nВыберите профессию...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "🗡️ Меч":
        await message.answer("🗡️ <b>МЕЧ</b>\n\nУровень вашего меча...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "👹 Боссы":
        await message.answer("👹 <b>БОССЫ</b>\n\nАктивные боссы...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "🎰 Казино":
        await message.answer("🎰 <b>КАЗИНО</b>\n\nВыберите игру...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "🏪 Магазин":
        await message.answer("🏪 <b>МАГАЗИН</b>\n\nТовары...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "📊 Профиль":
        await cmd_profile(message)
    
    elif text == "🏆 Топ":
        await cmd_top(message)
    
    elif text == "🎁 Ежедневный бонус":
        await cmd_daily(message)
    
    elif text == "🐉 Питомцы":
        await message.answer("🐉 <b>ПИТОМЦЫ</b>\n\nВаши питомцы...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "🏆 Клан":
        await message.answer("🏆 <b>КЛАН</b>\n\nУправление кланом...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "💍 Брак":
        await message.answer("💍 <b>БРАК</b>\n\nУправление браком...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "📈 Акции":
        await message.answer("📈 <b>АКЦИИ</b>\n\nФондовый рынок...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "🪙 Крипта":
        await message.answer("🪙 <b>КРИПТОВАЛЮТЫ</b>\n\nКриптобиржа...\n(Функционал в разработке)", parse_mode="HTML")
    
    elif text == "◀️ Назад в меню":
        await message.answer("🏠 Главное меню", reply_markup=get_main_keyboard())
    
    elif text in ["💰 Выдать монеты", "💎 Выдать алмазы", "👑 Выдать VIP", "🚫 Бан/Разбан", 
                  "📢 Рассылка", "📊 Статистика", "⚙️ Настройки игры", "👹 Создать босса",
                  "🎉 Создать ивент", "🔧 Логи"]:
        if not await is_admin(message.from_user.id):
            await message.answer("❌ Доступ запрещен!")
            return
        await message.answer(f"⚙️ {text}\n\n(Функционал админки в разработке)")
    
    else:
        await message.answer("❓ Неизвестная команда. Используйте /help")

# ============================================================================
# ЗАПУСК БОТА
# ============================================================================

async def main():
    # Создание таблиц БД
    await db.create_tables()
    logger.info("✅ База данных инициализирована")
    
    # Запуск бота
    logger.info(f"🚀 Запуск {BOT_NAME}...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("🛑 Бот остановлен")
