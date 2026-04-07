"""
🔥 RF BOT - ГЛАВНЫЙ ФАЙЛ ЗАПУСКА
🤖 TELEGRAM BOT С ПОЛНОЙ ИГРОВОЙ МЕХАНИКОЙ
📊 28 ТАБЛИЦ БД, 31 VIP, 30 РЕСУРСОВ, 60 ПРОФЕССИЙ, 30 МЕЧЕЙ, 15 БОССОВ, 13 КАЗИНО ИГР
"""

import asyncio
import logging
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, ParseMode
from aiogram.utils.exceptions import BotKicked, BotBlocked, Unauthorized
import config.settings as cfg
from core.database import db_manager, User, Inventory, Resource, Sword, Pet, Clan, Business, Achievement, Quest, Transaction, CasinoGame, Boss, GameSetting, BotStatistic
from sqlalchemy import and_, func, desc

# =============================================================================
# 🔧 НАСТРОЙКИ ЛОГИРОВАНИЯ
# =============================================================================

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('rf_bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# =============================================================================
# 🤖 ИНИЦИАЛИЗАЦИЯ БОТА
# =============================================================================

bot = Bot(token=cfg.BOT_TOKEN, parse_mode=ParseMode.HTML)
storage = MemoryStorage()
dp = Dispatcher(bot, storage=storage)

# =============================================================================
# ⌨️ КЛАВИАТУРЫ
# =============================================================================

def main_keyboard(user_vip_level=0):
    """Основная клавиатура"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=3)
    buttons = [
        '⛏️ Шахта', '💼 Работа', '🎰 Казино',
        '🏪 Магазин', '👤 Профиль', '🗡️ Меч',
        '🐉 Питомцы', '🏆 Клан', '📊 Топ',
        '🎁 Ежедневно', '📋 Квесты', '⚙️ Меню'
    ]
    if user_vip_level >= 5:
        buttons.extend(['📈 Акции', '🪙 Крипта'])
    if user_vip_level >= 10:
        buttons.extend(['👹 Боссы', '⚔️ PvP'])
    kb.add(*[KeyboardButton(text=b) for b in buttons])
    return kb


def admin_keyboard():
    """Админ панель"""
    kb = InlineKeyboardMarkup(row_width=2)
    sections = [
        ('💰 Экономика', 'admin_economy'),
        ('🎁 Предметы', 'admin_items'),
        ('👑 VIP', 'admin_vip'),
        ('👹 Боссы', 'admin_bosses'),
        ('🏪 Магазин', 'admin_shop'),
        ('🎲 Казино', 'admin_casino'),
        ('👥 Пользователи', 'admin_users'),
        ('⚙️ Настройки', 'admin_settings'),
        ('📊 Статистика', 'admin_stats'),
        ('🎉 Ивенты', 'admin_events'),
        ('🔧 Система', 'admin_system'),
    ]
    for text, callback in sections:
        kb.insert(InlineKeyboardButton(text, callback_data=callback))
    kb.add(InlineKeyboardButton('❌ Закрыть', callback_data='admin_close'))
    return kb


def casino_keyboard():
    """Клавиатура казино"""
    kb = InlineKeyboardMarkup(row_width=3)
    games = [
        ('🎡 Рулетка', 'casino_roulette'),
        ('🎰 Слоты', 'casino_slots'),
        ('🎲 Кости', 'casino_dice'),
        ('🃏 Блэкджек', 'casino_blackjack'),
        ('⚡ Краш', 'casino_crash'),
        ('🎯 Угадай число', 'casino_guess'),
        ('🪙 Орел/Решка', 'casino_coin'),
        ('🎰 Покер', 'casino_poker'),
        ('🎡 Колесо', 'casino_wheel'),
    ]
    for text, callback in games:
        kb.insert(InlineKeyboardButton(text, callback_data=callback))
    kb.add(InlineKeyboardButton('🔙 Назад', callback_data='main_menu'))
    return kb


def mine_keyboard():
    """Клавиатура шахты"""
    kb = InlineKeyboardMarkup(row_width=5)
    tiers = [
        ('🪨 Обычные', 'mine_common'),
        ('💎 Редкие', 'mine_rare'),
        ('🌟 Эпические', 'mine_epic'),
        ('🔮 Легендарные', 'mine_legendary'),
        ('🌀 Мифические', 'mine_mythic'),
    ]
    for text, callback in tiers:
        kb.insert(InlineKeyboardButton(text, callback_data=callback))
    kb.add(InlineKeyboardButton('🔙 Назад', callback_data='main_menu'))
    return kb


# =============================================================================
# 📊 ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# =============================================================================

async def get_user(user_id: int, session=None):
    """Получить или создать пользователя"""
    close_session = False
    if session is None:
        session = db_manager.get_session()
        close_session = True
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            user = User(id=user_id)
            session.add(user)
            session.commit()
            session.refresh(user)
        return user
    finally:
        if close_session:
            session.close()


async def update_balance(user_id: int, amount: int, currency: str = 'coins', description: str = '', session=None):
    """Обновить баланс пользователя"""
    close_session = False
    if session is None:
        session = db_manager.get_session()
        close_session = True
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            return False
        
        balance_before = getattr(user, currency, 0)
        new_balance = balance_before + amount
        
        if new_balance < 0:
            return False
        
        setattr(user, currency, new_balance)
        
        # Логирование транзакции
        transaction = Transaction(
            user_id=user_id,
            transaction_type='earn' if amount > 0 else 'spend',
            amount=abs(amount),
            currency=currency,
            description=description,
            balance_before=balance_before,
            balance_after=new_balance
        )
        session.add(transaction)
        session.commit()
        return True
    except Exception as e:
        session.rollback()
        logger.error(f"Error updating balance: {e}")
        return False
    finally:
        if close_session:
            session.close()


def format_number(num: int) -> str:
    """Красивое форматирование чисел"""
    if num >= 1_000_000_000_000:
        return f"{num / 1_000_000_000_000:.2f}T"
    elif num >= 1_000_000_000:
        return f"{num / 1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"{num / 1_000_000:.2f}M"
    elif num >= 1_000:
        return f"{num / 1_000:.2f}K"
    return str(num)


# =============================================================================
# 👤 ОСНОВНЫЕ ХЕНДЛЕРЫ
# =============================================================================

@dp.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    """Команда /start"""
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    
    session = db_manager.get_session()
    try:
        user = session.query(User).filter_by(id=user_id).first()
        
        if not user:
            # Новый пользователь
            referrer_id = None
            if message.get_args():
                try:
                    referrer_id = int(message.get_args())
                except ValueError:
                    pass
            
            user = User(
                id=user_id,
                username=username,
                first_name=first_name,
                referred_by=referrer_id
            )
            session.add(user)
            
            # Обновление счетчика рефералов
            if referrer_id:
                referrer = session.query(User).filter_by(id=referrer_id).first()
                if referrer:
                    referrer.referrals_count += 1
            
            session.commit()
            
            welcome_text = f"""
🔥 <b>RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ ВЕРСИЯ!</b>

👋 Привет, <b>{first_name}</b>!

🎁 Ты получил стартовый бонус:
💰 <b>1,000,000 ₽</b>
⚡ <b>100 Энергии</b>

🎮 Доступные возможности:
• ⛏️ Шахта - 30 видов ресурсов
• 💼 Работа - 60+ профессий  
• 🎰 Казино - 13 игр
• 🗡️ Меч - 30 уровней прокачки
• 👹 Боссы - epic сражения
• 🏪 Магазин - зелья, кейсы, бизнесы
• 🐉 Питомцы - 30 видов
• ✨ Руны - 25 видов
• 🏆 Клан - создай свой клан
• 💍 Брак - найди пару
• 📈 Акции и Крипта

👑 Твой статус: <b>⭐ Новичок</b>

Жми /help для подробной инструкции!
            """
            await message.answer(welcome_text, reply_markup=main_keyboard())
        else:
            # Возвращающийся пользователь
            user.last_active = datetime.utcnow()
            session.commit()
            
            vip_info = cfg.VIP_LEVELS.get(user.vip_level, {})
            vip_name = vip_info.get('name', '⭐ Новичок')
            
            text = f"""
🔥 <b>RF BOT - С возвращением!</b>

👤 <b>{first_name}</b>, ты снова в игре!

💰 Баланс: <b>{format_number(user.coins)} ₽</b>
💎 Алмазы: <b>{format_number(user.gems)}</b>
⚡ Энергия: <b>{user.energy}/{user.get_max_energy()}</b>
👑 VIP: <b>{vip_name}</b>
📊 Уровень: <b>{user.level}</b>

Выбирай занятие в меню! 👇
            """
            await message.answer(text, reply_markup=main_keyboard(user.vip_level))
    finally:
        session.close()


@dp.message_handler(commands=['help'])
async def cmd_help(message: types.Message):
    """Команда /help"""
    help_text = """
🔥 <b>RF BOT - ПОЛНАЯ ИНСТРУКЦИЯ</b>

⛏️ <b>ШАХТА</b>
Добывай ресурсы от 🪨 Камня до 🌀 Изначального
Кулдаун: 10 секунд
Цена ресурсов: от 100 ₽ до 10 квадриллионов ₽

💼 <b>РАБОТА</b>
60+ профессий от 👷‍♂️ Строителя до 👑 Верховного монарха
Доход: от 10,000 ₽ до 100 квадриллионов ₽
Кулдаун: 5 минут
VIP множитель влияет на доход!

🎰 <b>КАЗИНО</b>
13 игр: Рулетка, Слоты, Кости, Блэкджек, Краш и др.
Макс выигрыш: до 500 млрд ₽
RTP: 95-99.5%

🗡️ <b>МЕЧ</b>
30 уровней прокачки
Урон: от 5 до 25,000,000
Требует ресурсы для улучшения

👹 <b>БОССЫ</b>
15 боссов с HP до 10 млрд
Награды до 1 трлн ₽
Топ-1 получает 30% от пула

🏪 <b>МАГАЗИН</b>
• Зелья (энергия, баффы)
• Кейсы (обычные → абсолютные)
• Бизнесы (пассивный доход)
• Оружие и броня

🐉 <b>ПИТОМЦЫ</b>
30 видов питомцев
Бонусы: опыт, энергия, удача, атака
Эволюция и прокачка

✨ <b>РУНЫ</b>
25 видов рун
Вставка в оружие и броню
Комбинации для бонусов

🏆 <b>КЛАН</b>
Создание: 100 млн ₽
Клановый банк
Клановые боссы
Достижения

💍 <b>БРАК</b>
Свадьба: 10 млн ₽
+25% к доходу пары
Совместный банк

📈 <b>АКЦИИ И КРИПТА</b>
20+ акций компаний
15+ криптовалют
Стейкинг и дивиденды

🎁 <b>ЕЖЕДНЕВНЫЙ БОНУС</b>
Зависит от VIP уровня
От 0 ₽ до 1 трлн ₽

📋 <b>КВЕСТЫ</b>
Ежедневные, еженедельные, сезонные
Награды за выполнение

🏆 <b>ДОСТИЖЕНИЯ</b>
50+ ачивок
Уникальные титулы
Щедрые награды

👑 <b>VIP СИСТЕМА</b>
31 уровень
Множители до x250,000
Бонусы энергии
Ежедневные выплаты

🔥 ПРИЯТНОЙ ИГРЫ!
    """
    await message.answer(help_text)


@dp.message_handler(commands=['profile'])
async def cmd_profile(message: types.Message):
    """Команда /profile"""
    user_id = message.from_user.id
    session = db_manager.get_session()
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            await message.answer("❌ Сначала нажмите /start")
            return
        
        vip_info = cfg.VIP_LEVELS.get(user.vip_level, {})
        vip_name = vip_info.get('name', '⭐ Новичок')
        vip_mult = vip_info.get('multiplier', 1)
        
        sword_info = cfg.SWORD_LEVELS.get(user.sword_level, {})
        sword_name = sword_info.get('name', '🗡️ Деревянный')
        sword_dmg = sword_info.get('damage', 5)
        
        # Подсчет ресурсов
        resources_count = session.query(func.sum(Resource.quantity)).filter_by(user_id=user_id).scalar() or 0
        
        # Подсчет бизнесов
        businesses_count = session.query(func.count(Business.id)).filter_by(user_id=user_id).scalar() or 0
        
        # Подсчет достижений
        achievements_done = session.query(func.count(Achievement.id)).filter_by(user_id=user_id, completed=True).scalar() or 0
        
        profile_text = f"""
👤 <b>ПРОФИЛЬ ИГРОКА</b>

📛 <b>{user.first_name or 'Игрок'}</b>
🆔 ID: <code>{user.id}</code>

💰 <b>ФИНАНСЫ</b>
├─ Монеты: <b>{format_number(user.coins)} ₽</b>
├─ Алмазы: <b>{format_number(user.gems)} 💎</b>
└─ Донат: <b>{format_number(user.donate_coins)} 👑</b>

📊 <b>ПРОГРЕСС</b>
├─ Уровень: <b>{user.level}</b>
├─ Опыт: <b>{format_number(user.exp)}</b>
├─ Энергия: <b>{user.energy}/{user.get_max_energy()} ⚡</b>
└─ VIP: <b>{vip_name} (x{vip_mult})</b>

⚔️ <b>ЭКИПИРОВКА</b>
├─ Меч: <b>{sword_name}</b> ({sword_dmg} урона)
├─ Питомец: <b>{user.pet_id or 'Нет'}</b> (ур. {user.pet_level})
└─ Руны: <b>0/3</b>

📦 <b>ИНВЕНТАРЬ</b>
├─ Ресурсы: <b>{format_number(resources_count)}</b>
├─ Бизнесы: <b>{businesses_count}</b>
└─ Достижения: <b>{achievements_done}/50</b>

📈 <b>СТАТИСТИКА</b>
├─ Добыто в шахте: <b>{format_number(user.total_mined)}</b>
├─ Выполнено работ: <b>{format_number(user.total_worked)}</b>
├─ Выиграно в казино: <b>{format_number(user.total_casino_won)}</b>
├─ Убито боссов: <b>{user.bosses_killed}</b>
└─ Побед в дуэлях: <b>{user.duels_won}</b>

💍 <b>СОЦИАЛЬНОЕ</b>
├─ Клан: <b>{'Нет' if not user.clan_id else user.clan_id}</b>
├─ Брак: <b>{'Нет' if not user.marriage_partner_id else '❤️'}</b>
└─ Рефералов: <b>{user.referrals_count}</b>
        """
        
        await message.answer(profile_text, reply_markup=main_keyboard(user.vip_level))
    finally:
        session.close()


@dp.message_handler(commands=['admin'])
async def cmd_admin(message: types.Message):
    """Команда /admin"""
    user_id = message.from_user.id
    
    if user_id not in cfg.ADMIN_IDS:
        await message.answer("❌ Доступ запрещен!")
        return
    
    admin_text = f"""
🛡️ <b>RF BOT - АДМИН ПАНЕЛЬ</b>

👤 Вы вошли как: <code>@{message.from_user.username or user_id}</code>
📊 Статус: <b>АКТИВЕН</b>
📅 Последний вход: {datetime.now().strftime('%d.%m.%Y %H:%M')}

<b>ВЫБЕРИТЕ РАЗДЕЛ:</b>
    """
    
    await message.answer(admin_text, reply_markup=admin_keyboard())


# =============================================================================
# ⛏️ ШАХТА
# =============================================================================

@dp.message_handler(lambda message: message.text == '⛏️ Шахта')
async def mine_command(message: types.Message):
    """Шахта - добыча ресурсов"""
    user_id = message.from_user.id
    session = db_manager.get_session()
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            await message.answer("❌ Сначала /start")
            return
        
        # Проверка кулдауна
        now = datetime.utcnow()
        if user.mine_cooldown_end and user.mine_cooldown_end > now:
            cooldown_seconds = int((user.mine_cooldown_end - now).total_seconds())
            await message.answer(f"⏳ Кулдаун: {cooldown_seconds} сек.")
            return
        
        # Проверка энергии
        if user.energy < 10:
            await message.answer("❌ Недостаточно энергии! Выпей зелье или подожди регенерации.")
            return
        
        # Выбор случайного ресурса на основе уровня
        import random
        resource_tier = min(30, max(1, user.level // 3))
        resource_id = random.randint(max(1, resource_tier - 2), min(30, resource_tier + 2))
        
        resource = cfg.MINE_RESOURCES.get(resource_id)
        if not resource:
            resource = cfg.MINE_RESOURCES[1]
        
        # Количество добытого
        quantity = random.randint(resource['min_drop'], resource['max_drop'])
        
        # Применяем VIP множитель и удачу
        vip_mult = user.get_vip_multiplier()
        luck_mult = user.luck_buff
        final_quantity = int(quantity * vip_mult * luck_mult)
        
        # Добавляем ресурс
        existing_resource = session.query(Resource).filter_by(user_id=user_id, resource_id=resource_id).first()
        if existing_resource:
            existing_resource.quantity += final_quantity
        else:
            new_resource = Resource(user_id=user_id, resource_id=resource_id, quantity=final_quantity)
            session.add(new_resource)
        
        # Обновляем статистику
        user.energy -= 10
        user.total_mined += final_quantity
        user.exp += resource['exp'] * vip_mult
        user.mine_cooldown_end = now + timedelta(seconds=cfg.ECONOMY_SETTINGS['mine_cooldown'])
        user.last_mine = now
        
        session.commit()
        
        # Проверка уровня
        level_up = False
        exp_needed = user.level * 1000
        if user.exp >= exp_needed:
            user.level += 1
            user.exp -= exp_needed
            level_up = True
        
        mine_text = f"""
⛏️ <b>ДОБЫЧА РЕСУРСОВ</b>

Вы добыли:
{resource['name']} x <b>{format_number(final_quantity)}</b>

💰 Цена за шт: <b>{format_number(resource['price'])} ₽</b>
💎 Общая стоимость: <b>{format_number(final_quantity * resource['price'])} ₽</b>

📊 Получено опыта: <b>{format_number(int(resource['exp'] * vip_mult))}</b>
⚡ Потрачено энергии: <b>10</b>
👑 VIP множитель: <b>x{vip_mult}</b>

⏳ Следующая добыча через: {cfg.ECONOMY_SETTINGS['mine_cooldown']} сек.
        """
        
        if level_up:
            mine_text += f"\n\n🎉 <b>НОВЫЙ УРОВЕНЬ: {user.level}!</b>"
        
        await message.answer(mine_text, reply_markup=mine_keyboard())
    finally:
        session.close()


# =============================================================================
# 💼 РАБОТА
# =============================================================================

@dp.message_handler(lambda message: message.text == '💼 Работа')
async def work_command(message: types.Message):
    """Работа - заработок монет"""
    user_id = message.from_user.id
    session = db_manager.get_session()
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            await message.answer("❌ Сначала /start")
            return
        
        # Проверка кулдауна
        now = datetime.utcnow()
        if user.work_cooldown_end and user.work_cooldown_end > now:
            cooldown_minutes = int((user.work_cooldown_end - now).total_seconds() / 60)
            await message.answer(f"⏳ Кулдаун: {cooldown_minutes} мин.")
            return
        
        # Выбор профессии на основе уровня и VIP
        available_jobs = [j for j_id, j in cfg.WORK_PROFESSIONS.items() 
                         if j.get('req_vip', 0) <= user.vip_level and j_id <= user.level * 2]
        
        if not available_jobs:
            available_jobs = [cfg.WORK_PROFESSIONS[1]]
        
        import random
        job = random.choice(available_jobs)
        
        # Расчет заработка
        base_earn = random.randint(job['min_earn'], job['max_earn'])
        vip_mult = user.get_vip_multiplier()
        final_earn = int(base_earn * vip_mult * user.attack_buff)
        
        # Обновление данных
        user.coins += final_earn
        user.total_worked += 1
        user.exp += job['exp']
        user.work_cooldown_end = now + timedelta(seconds=job['cooldown'])
        user.last_work = now
        
        session.commit()
        
        work_text = f"""
💼 <b>ВЫПОЛНЕНИЕ РАБОТЫ</b>

Профессия: <b>{job['name']}</b>

💰 Заработано: <b>{format_number(final_earn)} ₽</b>
📊 Получено опыта: <b>{format_number(job['exp'])}</b>
👑 VIP множитель: <b>x{vip_mult}</b>

⏳ Следующая работа через: {job['cooldown'] // 60} мин.
        """
        
        await message.answer(work_text, reply_markup=main_keyboard(user.vip_level))
    finally:
        session.close()


# =============================================================================
# 🎰 КАЗИНО
# =============================================================================

@dp.message_handler(lambda message: message.text == '🎰 Казино')
async def casino_command(message: types.Message):
    """Казино - выбор игры"""
    await message.answer("🎰 <b>ВЫБЕРИТЕ ИГРУ:</b>", reply_markup=casino_keyboard())


# =============================================================================
# 👤 ПРОФИЛЬ
# =============================================================================

@dp.message_handler(lambda message: message.text == '👤 Профиль')
async def profile_button(message: types.Message):
    """Кнопка профиля"""
    await cmd_profile(message)


# =============================================================================
# 🎁 ЕЖЕДНЕВНЫЙ БОНУС
# =============================================================================

@dp.message_handler(lambda message: message.text == '🎁 Ежедневно')
async def daily_command(message: types.Message):
    """Ежедневный бонус"""
    user_id = message.from_user.id
    session = db_manager.get_session()
    
    try:
        user = session.query(User).filter_by(id=user_id).first()
        if not user:
            await message.answer("❌ Сначала /start")
            return
        
        now = datetime.utcnow()
        
        # Проверка 24 часов
        if user.last_daily:
            delta = now - user.last_daily
            if delta.total_seconds() < 86400:
                hours_left = int((86400 - delta.total_seconds()) / 3600)
                await message.answer(f"⏳ Следующий бонус через: {hours_left} ч.")
                return
        
        # Расчет бонуса
        vip_info = cfg.VIP_LEVELS.get(user.vip_level, {})
        base_bonus = vip_info.get('daily_bonus', 0)
        
        if base_bonus == 0:
            await message.answer("❌ Ваш VIP уровень не дает ежедневный бонус. Повысьте VIP!")
            return
        
        user.coins += base_bonus
        user.last_daily = now
        
        session.commit()
        
        await message.answer(f"""
🎁 <b>ЕЖЕДНЕВНЫЙ БОНУС ПОЛУЧЕН!</b>

💰 Сумма: <b>{format_number(base_bonus)} ₽</b>
👑 VIP уровень: <b>{vip_info.get('name', 'Новичок')}</b>

Заходи завтра за новым бонусом!
        """)
    finally:
        session.close()


# =============================================================================
# 📊 ТОП
# =============================================================================

@dp.message_handler(lambda message: message.text == '📊 Топ')
async def top_command(message: types.Message):
    """Топ игроков"""
    session = db_manager.get_session()
    
    try:
        top_users = session.query(User).order_by(desc(User.coins)).limit(10).all()
        
        top_text = "🏆 <b>ТОП-10 БОГАЧЕЙ</b>\n\n"
        
        for i, u in enumerate(top_users, 1):
            medal = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f'{i}.'
            name = u.first_name or f'User {u.id}'
            top_text += f"{medal} <b>{name}</b> - {format_number(u.coins)} ₽\n"
        
        await message.answer(top_text)
    finally:
        session.close()


# =============================================================================
# 🔙 НАЗАД В МЕНЮ
# =============================================================================

@dp.callback_query_handler(lambda c: c.data == 'main_menu')
async def back_to_menu(callback: types.CallbackQuery):
    """Вернуться в главное меню"""
    await callback.message.delete()
    await cmd_start(callback.message)


# =============================================================================
# 🛡️ АДМИН ПАНЕЛЬ - CALLBACK
# =============================================================================

@dp.callback_query_handler(lambda c: c.data.startswith('admin_'))
async def admin_callback(callback: types.CallbackQuery):
    """Обработка админ кнопок"""
    user_id = callback.from_user.id
    
    if user_id not in cfg.ADMIN_IDS:
        await callback.answer("❌ Доступ запрещен!", show_alert=True)
        return
    
    action = callback.data.replace('admin_', '')
    
    if action == 'close':
        await callback.message.delete()
        return
    
    await callback.answer(f"🚧 Раздел в разработке: {action}")


# =============================================================================
# 🔄 ФОНОВЫЕ ЗАДАЧИ
# =============================================================================

async def background_tasks():
    """Фоновые задачи"""
    while True:
        try:
            await asyncio.sleep(60)  # Каждую минуту
            
            session = db_manager.get_session()
            try:
                # Регенерация энергии
                session.query(User).update({
                    User.energy: func.min(User.energy + cfg.ECONOMY_SETTINGS['energy_regen_per_min'], User.max_energy)
                })
                
                # Обновление статистики бота
                total_users = session.query(func.count(User.id)).scalar()
                active_today = session.query(func.count(User.id)).filter(
                    User.last_active >= datetime.utcnow() - timedelta(days=1)
                ).scalar()
                
                stat = BotStatistic(
                    total_users=total_users,
                    active_users_today=active_today
                )
                session.add(stat)
                
                session.commit()
            finally:
                session.close()
                
        except Exception as e:
            logger.error(f"Background task error: {e}")


# =============================================================================
# 🚀 ЗАПУСК БОТА
# =============================================================================

async def on_startup(dp):
    """При запуске"""
    logger.info("🔥 RF BOT ЗАПУСКАЕТСЯ...")
    
    # Инициализация БД
    db_manager.init_db()
    logger.info("✅ База данных инициализирована (28 таблиц)")
    
    # Запуск фоновых задач
    asyncio.create_task(background_tasks())
    
    logger.info(f"👑 Admin IDs: {cfg.ADMIN_IDS}")
    logger.info("✅ RF BOT ГОТОВ К РАБОТЕ!")


async def on_shutdown(dp):
    """При остановке"""
    logger.info("🛑 RF BOT ОСТАНАВЛИВАЕТСЯ...")
    await bot.close()


if __name__ == '__main__':
    from aiogram import executor
    
    logger.info("=" * 60)
    logger.info("🔥 RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ ВЕРСИЯ")
    logger.info("=" * 60)
    logger.info(f"📊 Конфигурация:")
    logger.info(f"   • VIP уровней: {len(cfg.VIP_LEVELS)}")
    logger.info(f"   • Ресурсов шахты: {len(cfg.MINE_RESOURCES)}")
    logger.info(f"   • Профессий: {len(cfg.WORK_PROFESSIONS)}")
    logger.info(f"   • Уровней меча: {len(cfg.SWORD_LEVELS)}")
    logger.info(f"   • Боссов: {len(cfg.BOSSES)}")
    logger.info(f"   • Игр казино: {len(cfg.CASINO_GAMES)}")
    logger.info(f"   • Донат наборов: {len(cfg.DONATE_PACKS)}")
    logger.info(f"   • Питомцев: {len(cfg.PETS)}")
    logger.info(f"   • Рун: {len(cfg.RUNES)}")
    logger.info(f"   • Достижений: {len(cfg.ACHIEVEMENTS)}")
    logger.info("=" * 60)
    
    executor.start_polling(dp, skip_updates=True, on_startup=on_startup, on_shutdown=on_shutdown)
