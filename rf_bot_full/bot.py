# RF Bot - Главный файл запуска
# Мега-Ультра-Топовая Версия

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.utils.executor import start_webhook
from datetime import datetime
import sys

# Импорт конфигурации
from config.settings import (
    BOT_TOKEN, ADMIN_IDS, BOT_NAME,
    VIP_LEVELS, MINE_RESOURCES, PROFESSIONS, BOSSES,
    CASINO_GAMES, DONATE_PACKS, SHOP_ITEMS, PETS, RUNES,
    GAME_SETTINGS, format_money
)

# Импорт моделей БД
from models.database import init_db, User, Resource, Business, Pet, Achievement, Quest

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('rf_bot.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Инициализация бота
bot = Bot(token=BOT_TOKEN, parse_mode=types.ParseMode.HTML)
storage = MemoryStorage()
dp = Dispatcher(bot, storage=storage)

# Глобальные переменные
db_session = None
active_bosses = {}
active_events = {}

# ============================================================
# 🎹 КЛАВИАТУРЫ
# ============================================================

def main_keyboard():
    """Главное меню"""
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    buttons = [
        '⛏️ Шахта', '💼 Работа', '🎰 Казино',
        '🏪 Магазин', '👤 Профиль', '🎒 Инвентарь',
        '📊 Топ', '🏆 Достижения', '📋 Квесты',
        '🐉 Питомцы', '✨ Руны', '💼 Бизнес',
        '👥 Клан', '💍 Брак', '🔮 Аукцион',
        '📈 Биржа', '🪙 Крипта', '🎁 Ежедневно',
        'ℹ️ Помощь', '⚙️ Настройки', '🛡️ Админка'
    ]
    keyboard.add(*buttons)
    return keyboard


def mine_keyboard():
    """Клавиатура шахты"""
    keyboard = types.InlineKeyboardMarkup(row_width=5)
    buttons = []
    for res in MINE_RESOURCES[:20]:  # Первые 20 ресурсов
        buttons.append(types.InlineKeyboardButton(res['icon'], callback_data=f"mine_{res['id']}"))
    keyboard.add(*buttons)
    
    more_btn = types.InlineKeyboardButton("📄 Следующие ресурсы", callback_data="mine_page_2")
    back_btn = types.InlineKeyboardButton("🔙 Назад", callback_data="main_menu")
    keyboard.add(more_btn, back_btn)
    return keyboard


def work_keyboard():
    """Клавиатура работы"""
    keyboard = types.InlineKeyboardMarkup(row_width=3)
    buttons = []
    for prof in PROFESSIONS[:15]:  # Первые 15 профессий
        btn = types.InlineKeyboardButton(prof['name'], callback_data=f"work_{prof['id']}")
        buttons.append(btn)
    keyboard.add(*buttons)
    
    more_btn = types.InlineKeyboardButton("📄 Все профессии", callback_data="work_all")
    back_btn = types.InlineKeyboardButton("🔙 Назад", callback_data="main_menu")
    keyboard.add(more_btn, back_btn)
    return keyboard


def casino_keyboard():
    """Клавиатура казино"""
    keyboard = types.InlineKeyboardMarkup(row_width=3)
    buttons = []
    for game in CASINO_GAMES:
        btn = types.InlineKeyboardButton(game['name'], callback_data=f"casino_{game['id']}")
        buttons.append(btn)
    keyboard.add(*buttons)
    back_btn = types.InlineKeyboardButton("🔙 Назад", callback_data="main_menu")
    keyboard.add(back_btn)
    return keyboard


def shop_keyboard():
    """Клавиатура магазина"""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton("⚗️ Зелья", callback_data="shop_potions"),
        types.InlineKeyboardButton("📦 Кейсы", callback_data="shop_cases"),
        types.InlineKeyboardButton("💼 Бизнесы", callback_data="shop_businesses"),
        types.InlineKeyboardButton("🗡️ Оружие", callback_data="shop_weapons"),
        types.InlineKeyboardButton("🛡️ Броня", callback_data="shop_armor"),
        types.InlineKeyboardButton("🐾 Питомцы", callback_data="shop_pets"),
    ]
    keyboard.add(*buttons)
    back_btn = types.InlineKeyboardButton("🔙 Назад", callback_data="main_menu")
    keyboard.add(back_btn)
    return keyboard


def admin_keyboard():
    """Админ панель"""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    sections = [
        ("💰 Экономика", "admin_economy"),
        ("🎁 Предметы", "admin_items"),
        ("👑 VIP", "admin_vip"),
        ("👹 Боссы", "admin_bosses"),
        ("🏪 Магазин", "admin_shop"),
        ("🎲 Казино", "admin_casino"),
        ("👥 Пользователи", "admin_users"),
        ("⚙️ Настройки", "admin_settings"),
        ("📊 Статистика", "admin_stats"),
        ("🎉 Ивенты", "admin_events"),
        ("🔧 Система", "admin_system"),
    ]
    for name, cb in sections:
        keyboard.insert(types.InlineKeyboardButton(name, callback_data=cb))
    back_btn = types.InlineKeyboardButton("🔙 Выход", callback_data="main_menu")
    keyboard.add(back_btn)
    return keyboard


# ============================================================
# 📝 ХЕНДЛЕРЫ - ОСНОВНЫЕ КОМАНДЫ
# ============================================================

@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    """Команда /start"""
    user_id = message.from_user.id
    
    # Проверка на существование пользователя в БД
    user = db_session.query(User).filter_by(id=user_id).first()
    
    if not user:
        # Регистрация нового пользователя
        user = User(
            id=user_id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            last_name=message.from_user.last_name,
            coins=GAME_SETTINGS['start_coins'],
            energy=GAME_SETTINGS['start_energy'],
            max_energy=VIP_LEVELS[0]['energy']
        )
        db_session.add(user)
        db_session.commit()
        
        welcome_text = f"""
🎉 <b>Добро пожаловать в {BOT_NAME}!</b>

👋 Привет, {message.from_user.first_name}!

Ты успешно зарегистрировался и получил:
💰 <b>{format_money(GAME_SETTINGS['start_coins'])} ₽</b> стартового капитала
⚡ <b>{GAME_SETTINGS['start_energy']}</b> энергии

🎮 Начни свой путь к богатству:
• ⛏️ Добывай ресурсы в шахте
• 💼 Работай и получай зарплату
• 🎰 Испытай удачу в казино
• 👹 Сражайся с боссами
• 🏪 Покупай бизнесы и предметы

👑 Получи VIP статус для множителей до x250,000!

Нажми /help для подробной инструкции.
        """
        await message.answer(welcome_text, reply_markup=main_keyboard())
    else:
        # Возвращение игрока
        user.username = message.from_user.username
        user.first_name = message.from_user.first_name
        db_session.commit()
        
        text = f"""
🎮 <b>{BOT_NAME}</b>

С возвращением, {message.from_user.first_name}!

💰 Баланс: <b>{format_money(user.coins)} ₽</b>
💎 Алмазы: <b>{user.diamonds}</b>
⚡ Энергия: <b>{user.energy}/{user.max_energy}</b>
📊 Уровень: <b>{user.level}</b>
👑 VIP: <b>{VIP_LEVELS[user.vip_level]['name']}</b>

Выбери действие в меню!
        """
        await message.answer(text, reply_markup=main_keyboard())


@dp.message_handler(commands=['help'])
async def cmd_help(message: types.Message):
    """Команда /help"""
    help_text = f"""
📘 <b>СПРАВОЧНИК {BOT_NAME}</b>

🎯 <b>ОСНОВНЫЕ КОМАНДЫ:</b>

⛏️ <b>ШАХТА</b>
• Добывай 30 видов ресурсов
• От 🪨 Камня до 🌀 Изначального
• Кулдаун: {GAME_SETTINGS['mine_cooldown']} сек

💼 <b>РАБОТА</b>
• 60+ профессий
• Доход от 10,000 до 25,000,000,000 ₽
• Кулдаун: 5 минут
• Множитель от VIP статуса

🎰 <b>КАЗИНО</b>
• 13 игр: рулетка, слоты, кости, блэкджек, краш
• Максимальный выигрыш до 500,000,000,000 ₽
• Честные шансы

👹 <b>БОССЫ</b>
• 15 эпических боссов
• Награды до 1,000,000,000,000 ₽
• Рейды с друзьями

🏪 <b>МАГАЗИН</b>
• Зелья, кейсы, бизнесы
• Оружие и броня
• Питомцы и руны

👑 <b>VIP СТАТУС</b>
• 31 уровень VIP
• Множители до x250,000
• Ежедневные бонусы до 1,000,000,000,000 ₽
• Дополнительная энергия

🐉 <b>ПИТОМЦЫ</b>
• 30 уникальных питомцев
• Бонусы к добыче, работе, боям
• Система эволюции

✨ <b>РУНЫ</b>
• 25 видов рун
• Комбинируй для максимального эффекта
• Усиливай все аспекты игры

🏆 <b>ДОСТИЖЕНИЯ</b>
• 200+ достижений
• Награды за прогресс
• Соревнуйся с другими

📋 <b>КВЕСТЫ</b>
• Ежедневные задания
• Недельные испытания
• Сезонные события

👥 <b>СОЦИАЛЬНЫЕ ФУНКЦИИ</b>
• Кланы с общим банком
• Браки с бонусами
• Аукцион предметов
• Торговля акциями и криптой

🛡️ <b>АДМИН ПАНЕЛЬ</b>
• Полное управление игрой
• Выдача наград
• Создание ивентов
• Статистика и аналитика

📞 <b>ПОДДЕРЖКА:</b>
@admin_username
    """
    await message.answer(help_text)


@dp.message_handler(commands=['profile'])
async def cmd_profile(message: types.Message):
    """Команда /profile"""
    user_id = message.from_user.id
    user = db_session.query(User).filter_by(id=user_id).first()
    
    if not user:
        await message.answer("❌ Сначала нажмите /start для регистрации!")
        return
    
    # Получаем ресурсы
    resources = db_session.query(Resource).filter_by(user_id=user_id).all()
    total_resources_value = sum(r.quantity * next((res['price'] for res in MINE_RESOURCES if res['id'] == r.resource_id), 0) for r in resources)
    
    # Получаем бизнесы
    businesses = db_session.query(Business).filter_by(user_id=user_id, is_active=True).all()
    total_income = sum(b.income_per_hour for b in businesses)
    
    vip_info = VIP_LEVELS[user.vip_level]
    
    profile_text = f"""
👤 <b>ПРОФИЛЬ ИГРОКА</b>

📛 <b>{message.from_user.first_name}</b>
🆔 ID: <code>{user_id}</code>

💰 <b>ФИНАНСЫ:</b>
• Монеты: <b>{format_money(user.coins)} ₽</b>
• Алмазы: <b>{user.diamonds} 💎</b>
• Донат: <b>{user.donate_coins} 🪙</b>
• Стоимость ресурсов: <b>{format_money(int(total_resources_value))} ₽</b>

📊 <b>СТАТИСТИКА:</b>
• Уровень: <b>{user.level}</b>
• Опыт: <b>{format_money(user.xp)} XP</b>
• Энергия: <b>{user.energy}/{user.max_energy} ⚡</b>
• Меч: <b>Уровень {user.sword_level}</b>

👑 <b>VIP СТАТУС:</b>
• Уровень: <b>{vip_info['name']}</b>
• Множитель: <b>x{vip_info['multiplier']}</b>
• Ежедневный бонус: <b>{format_money(vip_info['daily_bonus'])} ₽</b>

💼 <b>БИЗНЕСЫ:</b>
• Количество: <b>{len(businesses)}</b>
• Доход в час: <b>{format_money(total_income)} ₽</b>

🎒 <b>ИНВЕНТАРЬ:</b>
• Ресурсов: <b>{len(resources)} видов</b>
• Предметов: <b>{len(user.inventory)}</b>
• Питомцев: <b>{len(user.pets)}</b>

📅 Регистрация: <code>{user.created_at.strftime('%d.%m.%Y %H:%M')}</code>
    """
    
    await message.answer(profile_text)


@dp.message_handler(commands=['top'])
async def cmd_top(message: types.Message):
    """Команда /top"""
    # Топ по монетам
    top_users = db_session.query(User).order_by(User.coins.desc()).limit(10).all()
    
    top_text = "🏆 <b>ТОП-10 БОГАЧЕЙ</b>\n\n"
    for i, user in enumerate(top_users, 1):
        medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
        top_text += f"{medal} <b>{user.first_name or 'Игрок'}</b> - {format_money(user.coins)} ₽\n"
    
    await message.answer(top_text)


@dp.message_handler(commands=['daily'])
async def cmd_daily(message: types.Message):
    """Команда /daily - ежедневный бонус"""
    from datetime import timedelta
    
    user_id = message.from_user.id
    user = db_session.query(User).filter_by(id=user_id).first()
    
    if not user:
        await message.answer("❌ Сначала нажмите /start!")
        return
    
    now = datetime.utcnow()
    
    if user.last_daily_time:
        time_diff = now - user.last_daily_time
        if time_diff.total_seconds() < GAME_SETTINGS['daily_bonus_time']:
            remaining = int(GAME_SETTINGS['daily_bonus_time'] - time_diff.total_seconds())
            hours = remaining // 3600
            minutes = (remaining % 3600) // 60
            await message.answer(f"⏰ Приходи завтра! Осталось: {hours}ч {minutes}м")
            return
    
    # Выдача бонуса
    vip_bonus = VIP_LEVELS[user.vip_level]['daily_bonus']
    user.coins += vip_bonus
    user.last_daily_time = now
    db_session.commit()
    
    await message.answer(f"""
🎁 <b>ЕЖЕДНЕВНЫЙ БОНУС ПОЛУЧЕН!</b>

💰 Сумма: <b>{format_money(vip_bonus)} ₽</b>
👑 Твой VIP: {VIP_LEVELS[user.vip_level]['name']}

Приходи завтра за новым бонусом!
    """)


# ============================================================
# ⛏️ ХЕНДЛЕРЫ - ШАХТА
# ============================================================

@dp.message_handler(lambda message: message.text == '⛏️ Шахта')
async def cmd_mine(message: types.Message):
    """Шахта"""
    user_id = message.from_user.id
    user = db_session.query(User).filter_by(id=user_id).first()
    
    if not user:
        await message.answer("❌ Сначала /start!")
        return
    
    # Проверка кулдауна
    if user.last_mine_time:
        from datetime import timedelta
        time_diff = datetime.utcnow() - user.last_mine_time
        if time_diff.total_seconds() < GAME_SETTINGS['mine_cooldown']:
            remaining = int(GAME_SETTINGS['mine_cooldown'] - time_diff.total_seconds())
            await message.answer(f"⏰ Кулдаун: {remaining} сек")
            return
    
    # Проверка энергии
    if user.energy < 10:
        await message.answer("⚠️ Недостаточно энергии! Выпей зелье или подожди регенерации.")
        return
    
    # Добыча случайного ресурса (упрощенно - первые 10 уровней)
    import random
    available_resources = [r for r in MINE_RESOURCES if r['price'] <= 1000000][:10]
    resource = random.choice(available_resources)
    
    # Количество dropped
    amount = random.randint(resource['min_drop'], resource['max_drop'])
    
    # Добавляем ресурс
    existing_resource = db_session.query(Resource).filter_by(
        user_id=user_id, resource_id=resource['id']
    ).first()
    
    if existing_resource:
        existing_resource.quantity += amount
    else:
        new_resource = Resource(
            user_id=user_id,
            resource_id=resource['id'],
            resource_name=resource['name'],
            quantity=amount
        )
        db_session.add(new_resource)
    
    # Обновляем статистику
    user.energy -= 10
    user.xp += resource['xp']
    user.last_mine_time = datetime.utcnow()
    db_session.commit()
    
    await message.answer(f"""
⛏️ <b>ДОБЫЧА РЕСУРСОВ!</b>

Ты добыл:
{resource['icon']} <b>{resource['name']}</b> x{amount}

💰 Стоимость: {format_money(amount * resource['price'])} ₽
⭐ Опыт: +{resource['xp']} XP
⚡ Энергия: -10

Кулдаун: {GAME_SETTINGS['mine_cooldown']} сек
    """)


# ============================================================
# 💼 ХЕНДЛЕРЫ - РАБОТА
# ============================================================

@dp.message_handler(lambda message: message.text == '💼 Работа')
async def cmd_work(message: types.Message):
    """Работа"""
    await message.answer("💼 <b>ВЫБЕРИ ПРОФЕССИЮ:</b>", reply_markup=work_keyboard())


@dp.callback_query_handler(lambda c: c.data.startswith('work_'))
async def callback_work(callback_query: types.CallbackQuery):
    """Обработка выбора профессии"""
    from datetime import timedelta
    
    user_id = callback_query.from_user.id
    user = db_session.query(User).filter_by(id=user_id).first()
    
    if not user:
        await callback_query.answer("❌ Сначала /start!", show_alert=True)
        return
    
    # Проверка кулдауна
    if user.last_work_time:
        time_diff = datetime.utcnow() - user.last_work_time
        if time_diff.total_seconds() < GAME_SETTINGS['work_cooldown']:
            remaining = int((GAME_SETTINGS['work_cooldown'] - time_diff.total_seconds()) / 60)
            await callback_query.answer(f"⏰ Кулдаун: {remaining} мин", show_alert=True)
            return
    
    if callback_query.data == 'work_all':
        # Показать все профессии
        await callback_query.answer("Все профессии доступны в полном меню!", show_alert=False)
        return
    
    # Получаем профессию
    try:
        prof_id = int(callback_query.data.split('_')[1])
        profession = next((p for p in PROFESSIONS if p['id'] == prof_id), None)
    except:
        await callback_query.answer("❌ Ошибка выбора профессии", show_alert=True)
        return
    
    if not profession:
        await callback_query.answer("❌ Профессия не найдена", show_alert=True)
        return
    
    # Проверка VIP требования
    if user.vip_level < profession.get('req_vip', 0):
        await callback_query.answer(
            f"❌ Требуется VIP уровень {profession.get('req_vip', 0)}",
            show_alert=True
        )
        return
    
    import random
    
    # Расчет заработка с VIP множителем
    base_earn = random.randint(profession['min_earn'], profession['max_earn'])
    vip_multiplier = VIP_LEVELS[user.vip_level]['multiplier']
    total_earn = base_earn * vip_multiplier
    
    # Обновление
    user.coins += total_earn
    user.xp += profession['xp']
    user.energy = min(user.energy + 20, user.max_energy)  # Восстановление энергии
    user.last_work_time = datetime.utcnow()
    db_session.commit()
    
    await callback_query.message.answer(f"""
💼 <b>ТЫ ОТРАБОТАЛ!</b>

Профессия: {profession['name']}
💰 Заработок: <b>{format_money(total_earn)} ₽</b>
👑 Множитель VIP: x{vip_multiplier}
⭐ Опыт: +{profession['xp']} XP
⚡ Энергия: +20

Следующая работа через 5 минут!
    """)
    await callback_query.answer()


# ============================================================
# 🎰 ХЕНДЛЕРЫ - КАЗИНО
# ============================================================

@dp.message_handler(lambda message: message.text == '🎰 Казино')
async def cmd_casino(message: types.Message):
    """Казино"""
    await message.answer("🎰 <b>ВЫБЕРИ ИГРУ:</b>", reply_markup=casino_keyboard())


# ============================================================
# 🏪 ХЕНДЛЕРЫ - МАГАЗИН
# ============================================================

@dp.message_handler(lambda message: message.text == '🏪 Магазин')
async def cmd_shop(message: types.Message):
    """Магазин"""
    await message.answer("🏪 <b>МАГАЗИН ПРЕДМЕТОВ:</b>", reply_markup=shop_keyboard())


# ============================================================
# 🛡️ ХЕНДЛЕРЫ - АДМИН ПАНЕЛЬ
# ============================================================

@dp.message_handler(lambda message: message.text == '🛡️ Админка')
@dp.message_handler(commands=['admin'])
async def cmd_admin(message: types.Message):
    """Админ панель"""
    user_id = message.from_user.id
    
    if user_id not in ADMIN_IDS:
        await message.answer("❌ Доступ запрещен! Только администраторы.")
        return
    
    await message.answer(
        f"🛡️ <b>АДМИН ПАНЕЛЬ</b>\n\n👤 Админ: {message.from_user.first_name}",
        reply_markup=admin_keyboard()
    )


@dp.callback_query_handler(lambda c: c.data.startswith('admin_'))
async def callback_admin(callback_query: types.CallbackQuery):
    """Обработка кнопок админки"""
    user_id = callback_query.from_user.id
    
    if user_id not in ADMIN_IDS:
        await callback_query.answer("❌ Доступ запрещен!", show_alert=True)
        return
    
    action = callback_query.data
    
    if action == 'admin_economy':
        await callback_query.message.answer("""
💰 <b>УПРАВЛЕНИЕ ЭКОНОМИКОЙ</b>

1.1 💸 Выдать монеты
1.2 💎 Выдать алмазы  
1.3 💰 Выдать донат-монеты
1.4 ➖ Списать монеты
1.5 📊 Просмотр экономики
1.6 ⚙️ Изменить курс обмена

Отправь номер команды (например: 1.1)
        """)
    
    elif action == 'admin_stats':
        # Сбор статистики
        total_users = db_session.query(User).count()
        total_coins = db_session.query(User).with_entities(func.sum(User.coins)).scalar() or 0
        total_diamonds = db_session.query(User).with_entities(func.sum(User.diamonds)).scalar() or 0
        
        stats_text = f"""
📊 <b>СИСТЕМНАЯ СТАТИСТИКА</b>

👥 Игроки:
• Всего: <b>{total_users}</b>

💰 Экономика:
• Всего монет: <b>{format_money(int(total_coins))} ₽</b>
• Всего алмазов: <b>{int(total_diamonds)} 💎</b>

🎮 Активность:
• Онлайн: подсчет...
• Игр сыграно: подсчет...

👹 Боссы:
• Активных: {len(active_bosses)}

🎉 Ивенты:
• Активных: {len(active_events)}
        """
        await callback_query.message.answer(stats_text)
    
    else:
        await callback_query.answer(f"Раздел '{action}' в разработке!", show_alert=True)


# ============================================================
# 🔙 НАЗАД В ГЛАВНОЕ МЕНЮ
# ============================================================

@dp.callback_query_handler(lambda c: c.data == 'main_menu')
async def callback_main_menu(callback_query: types.CallbackQuery):
    """Возврат в главное меню"""
    await callback_query.message.answer("🏠 Главное меню:", reply_markup=main_keyboard())
    await callback_query.answer()


# ============================================================
# 🔄 ЗАПУСК БОТА
# ============================================================

async def on_startup(dp):
    """Запуск при старте"""
    global db_session
    db_session = init_db()
    logger.info(f"✅ {BOT_NAME} запущен!")
    logger.info(f"👑 Админы: {ADMIN_IDS}")
    
    # Установка команд бота
    await bot.set_my_commands([
        types.BotCommand('start', '🚀 Запустить бота'),
        types.BotCommand('help', '📘 Справка'),
        types.BotCommand('profile', '👤 Профиль'),
        types.BotCommand('top', '🏆 Топ игроков'),
        types.BotCommand('daily', '🎁 Ежедневный бонус'),
        types.BotCommand('admin', '🛡️ Админ панель'),
    ])


async def on_shutdown(dp):
    """Закрытие при остановке"""
    logger.info("🛑 Бот останавливается...")
    if db_session:
        db_session.close()
    await bot.delete_webhook()


if __name__ == '__main__':
    logger.info(f"🚀 Запуск {BOT_NAME}...")
    
    try:
        start_webhook(
            dispatcher=dp,
            webhook_path='/webhook',
            skip_updates=True,
            on_startup=on_startup,
            on_shutdown=on_shutdown,
            host='0.0.0.0',
            port=8080
        )
    except Exception as e:
        logger.error(f"❌ Ошибка запуска: {e}")
        # Запуск через polling если webhook не работает
        executor.start_polling(dp, skip_updates=True, on_startup=on_startup, on_shutdown=on_shutdown)
