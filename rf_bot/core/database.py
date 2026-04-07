# RF BOT - БАЗА ДАННЫХ
# МОДЕЛИ И ФУНКЦИИ

from sqlalchemy import Column, Integer, String, BigInteger, Float, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
import asyncio

Base = declarative_base()

# ============================================================================
# 👤 МОДЕЛЬ ПОЛЬЗОВАТЕЛЯ
# ============================================================================

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger, unique=True, nullable=False, index=True)
    username = Column(String(100))
    first_name = Column(String(100))
    last_name = Column(String(100))
    
    # Экономика
    balance = Column(BigInteger, default=1_000_000)
    gems = Column(BigInteger, default=0)
    donate_coins = Column(BigInteger, default=0)
    
    # Прогресс
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    xp_to_next_level = Column(BigInteger, default=1000)
    
    # Энергия
    energy = Column(Integer, default=100)
    max_energy = Column(Integer, default=100)
    last_energy_regen = Column(DateTime, default=datetime.utcnow)
    
    # VIP
    vip_level = Column(Integer, default=0)
    vip_expire = Column(DateTime, nullable=True)
    
    # Профессия
    current_profession = Column(Integer, default=1)
    last_work_time = Column(DateTime, nullable=True)
    
    # Шахта
    current_mine_level = Column(Integer, default=1)
    last_mine_time = Column(DateTime, nullable=True)
    
    # Меч
    sword_level = Column(Integer, default=1)
    sword_damage = Column(Integer, default=5)
    
    # Статистика
    total_mined = Column(BigInteger, default=0)
    total_earned = Column(BigInteger, default=0)
    total_spent = Column(BigInteger, default=0)
    bosses_killed = Column(Integer, default=0)
    casino_wins = Column(BigInteger, default=0)
    casino_losses = Column(BigInteger, default=0)
    work_count = Column(Integer, default=0)
    mine_count = Column(Integer, default=0)
    
    # Социальное
    clan_id = Column(Integer, ForeignKey('clans.id'), nullable=True)
    marriage_partner_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    friends_count = Column(Integer, default=0)
    
    # Время
    registered_at = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_daily = Column(DateTime, nullable=True)
    last_bonus = Column(DateTime, nullable=True)
    
    # Настройки
    is_banned = Column(Boolean, default=False)
    ban_reason = Column(String(500), nullable=True)
    ban_until = Column(DateTime, nullable=True)
    notifications_enabled = Column(Boolean, default=True)
    
    # Инвентарь (JSON)
    inventory = Column(JSON, default=dict)
    equipped_runes = Column(JSON, default=list)
    pets = Column(JSON, default=list)
    
    # Связи
    clan = relationship("Clan", back_populates="members")
    marriage_partner = relationship("User", remote_side=[id], backref="spouse")
    
    def get_vip_multiplier(self):
        from config.settings import VIP_LEVELS
        return VIP_LEVELS.get(self.vip_level, {}).get("multiplier", 1)
    
    def get_max_energy(self):
        from config.settings import VIP_LEVELS, MAX_ENERGY_BASE
        base = MAX_ENERGY_BASE
        bonus = VIP_LEVELS.get(self.vip_level, {}).get("energy_bonus", 0)
        return base + bonus
    
    def to_dict(self):
        return {
            "id": self.id,
            "telegram_id": self.telegram_id,
            "username": self.username,
            "balance": self.balance,
            "gems": self.gems,
            "level": self.level,
            "xp": self.xp,
            "vip_level": self.vip_level,
            "energy": self.energy,
            "max_energy": self.max_energy,
            "sword_level": self.sword_level,
        }

# ============================================================================
# 🏆 КЛАН
# ============================================================================

class Clan(Base):
    __tablename__ = 'clans'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    owner_id = Column(BigInteger, nullable=False)
    
    # Уровень и прогресс
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    xp_to_next = Column(BigInteger, default=10000)
    
    # Банк
    bank_balance = Column(BigInteger, default=0)
    bank_gems = Column(BigInteger, default=0)
    
    # Статистика
    members_count = Column(Integer, default=1)
    total_bosses_killed = Column(Integer, default=0)
    total_donated = Column(BigInteger, default=0)
    
    # Создание
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Связи
    members = relationship("User", back_populates="clan")
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "level": self.level,
            "members_count": self.members_count,
            "bank_balance": self.bank_balance,
        }

# ============================================================================
# 💍 БРАК
# ============================================================================

class Marriage(Base):
    __tablename__ = 'marriages'
    
    id = Column(Integer, primary_key=True)
    user1_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    user2_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Дата
    married_at = Column(DateTime, default=datetime.utcnow)
    last_bonus = Column(DateTime, nullable=True)
    
    # Совместный банк
    joint_balance = Column(BigInteger, default=0)
    joint_gems = Column(BigInteger, default=0)
    
    # Статистика
    days_together = Column(Integer, default=0)
    
    def to_dict(self):
        return {
            "id": self.id,
            "user1_id": self.user1_id,
            "user2_id": self.user2_id,
            "days_together": self.days_together,
            "joint_balance": self.joint_balance,
        }

# ============================================================================
# 🐉 ПИТОМЕЦ
# ============================================================================

class Pet(Base):
    __tablename__ = 'pets'
    
    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Данные питомца
    pet_type = Column(Integer, nullable=False)  # ID из PETS
    name = Column(String(100), nullable=False)
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    happiness = Column(Integer, default=100)
    
    # Бонусы
    bonus_type = Column(String(50))
    bonus_value = Column(Integer, default=0)
    
    # Эволюция
    evolution_stage = Column(Integer, default=1)
    can_evolve = Column(Boolean, default=False)
    
    # Время
    obtained_at = Column(DateTime, default=datetime.utcnow)
    last_feed = Column(DateTime, nullable=True)
    last_play = Column(DateTime, nullable=True)
    
    def to_dict(self):
        return {
            "id": self.id,
            "pet_type": self.pet_type,
            "name": self.name,
            "level": self.level,
            "happiness": self.happiness,
        }

# ============================================================================
# ✨ РУНА
# ============================================================================

class Rune(Base):
    __tablename__ = 'runes'
    
    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Данные руны
    rune_type = Column(Integer, nullable=False)  # ID из RUNES
    level = Column(Integer, default=1)
    quality = Column(String(20), default="normal")  # normal, rare, epic, legendary
    
    # Бонусы
    bonus_value = Column(Integer, default=0)
    
    # Время
    obtained_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            "id": self.id,
            "rune_type": self.rune_type,
            "level": self.level,
            "bonus_value": self.bonus_value,
        }

# ============================================================================
# 🏪 БИЗНЕС
# ============================================================================

class Business(Base):
    __tablename__ = 'businesses'
    
    id = Column(Integer, primary_key=True)
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Данные бизнеса
    business_type = Column(Integer, nullable=False)  # ID из SHOP_BUSINESSES
    level = Column(Integer, default=1)
    
    # Доход
    income_per_hour = Column(BigInteger, default=0)
    total_earned = Column(BigInteger, default=0)
    
    # Время
    purchased_at = Column(DateTime, default=datetime.utcnow)
    last_collect = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            "id": self.id,
            "business_type": self.business_type,
            "level": self.level,
            "income_per_hour": self.income_per_hour,
        }

# ============================================================================
# 👹 БОСС
# ============================================================================

class Boss(Base):
    __tablename__ = 'bosses'
    
    id = Column(Integer, primary_key=True)
    
    # Данные босса
    boss_type = Column(Integer, nullable=False)  # ID из BOSSES
    name = Column(String(100), nullable=False)
    
    # Здоровье
    max_hp = Column(BigInteger, nullable=False)
    current_hp = Column(BigInteger, nullable=False)
    
    # Награды
    reward = Column(BigInteger, nullable=False)
    xp_reward = Column(BigInteger, nullable=False)
    
    # Время
    spawned_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Участники (JSON: {user_id: damage})
    damage_dealers = Column(JSON, default=dict)
    
    def to_dict(self):
        return {
            "id": self.id,
            "boss_type": self.boss_type,
            "name": self.name,
            "current_hp": self.current_hp,
            "max_hp": self.max_hp,
            "is_active": self.is_active,
        }

# ============================================================================
# 📋 КВЕСТ
# ============================================================================

class Quest(Base):
    __tablename__ = 'quests'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Данные квеста
    quest_type = Column(String(50), nullable=False)  # daily, weekly, story
    quest_id = Column(Integer, nullable=False)
    description = Column(Text, nullable=False)
    
    # Прогресс
    current_progress = Column(Integer, default=0)
    required_progress = Column(Integer, nullable=False)
    
    # Награда
    reward_coins = Column(BigInteger, default=0)
    reward_gems = Column(BigInteger, default=0)
    reward_xp = Column(BigInteger, default=0)
    
    # Статус
    is_completed = Column(Boolean, default=False)
    is_collected = Column(Boolean, default=False)
    
    # Время
    accepted_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)
    
    def to_dict(self):
        return {
            "id": self.id,
            "quest_id": self.quest_id,
            "description": self.description,
            "current_progress": self.current_progress,
            "required_progress": self.required_progress,
            "is_completed": self.is_completed,
        }

# ============================================================================
# 🏆 ДОСТИЖЕНИЕ
# ============================================================================

class Achievement(Base):
    __tablename__ = 'achievements'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Данные достижения
    achievement_id = Column(Integer, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    
    # Награда
    reward = Column(BigInteger, default=0)
    
    # Время
    unlocked_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            "id": self.id,
            "achievement_id": self.achievement_id,
            "name": self.name,
            "unlocked_at": self.unlocked_at,
        }

# ============================================================================
# 📊 СТАТИСТИКА
# ============================================================================

class GameStat(Base):
    __tablename__ = 'game_stats'
    
    id = Column(Integer, primary_key=True)
    stat_name = Column(String(100), unique=True, nullable=False)
    stat_value = Column(BigInteger, default=0)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ============================================================================
# 🎰 ИСТОРИЯ КАЗИНО
# ============================================================================

class CasinoHistory(Base):
    __tablename__ = 'casino_history'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Игра
    game_type = Column(String(50), nullable=False)
    bet = Column(BigInteger, nullable=False)
    win = Column(BigInteger, default=0)
    
    # Результат
    is_win = Column(Boolean, default=False)
    profit = Column(BigInteger, default=0)
    
    # Время
    played_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            "id": self.id,
            "game_type": self.game_type,
            "bet": self.bet,
            "win": self.win,
            "profit": self.profit,
        }

# ============================================================================
# 📦 ОТКРЫТИЕ КЕЙСОВ
# ============================================================================

class CaseOpen(Base):
    __tablename__ = 'case_opens'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Кейс
    case_type = Column(Integer, nullable=False)
    case_name = Column(String(100), nullable=False)
    
    # Выигрыш
    prize_type = Column(String(50), nullable=False)  # coins, item, gem
    prize_value = Column(BigInteger, nullable=False)
    prize_name = Column(String(100), nullable=True)
    
    # Редкость
    rarity = Column(String(20), default="common")
    
    # Время
    opened_at = Column(DateTime, default=datetime.utcnow)

# ============================================================================
# 📈 АКЦИИ
# ============================================================================

class Stock(Base):
    __tablename__ = 'stocks'
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    
    # Цена
    current_price = Column(Float, nullable=False)
    base_price = Column(Float, nullable=False)
    change_percent = Column(Float, default=0)
    
    # Объем
    volume = Column(BigInteger, default=0)
    
    # Время
    updated_at = Column(DateTime, default=datetime.utcnow)

class StockPortfolio(Base):
    __tablename__ = 'stock_portfolio'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    stock_symbol = Column(String(10), ForeignKey('stocks.symbol'), nullable=False)
    
    # Количество
    quantity = Column(Integer, default=0)
    avg_buy_price = Column(Float, default=0)
    
    # Время
    bought_at = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ============================================================================
# 🪙 КРИПТОВАЛЮТЫ
# ============================================================================

class Crypto(Base):
    __tablename__ = 'crypto'
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    
    # Цена
    current_price = Column(Float, nullable=False)
    base_price = Column(Float, nullable=False)
    change_percent = Column(Float, default=0)
    
    # Объем
    volume = Column(BigInteger, default=0)
    
    # Время
    updated_at = Column(DateTime, default=datetime.utcnow)

class CryptoPortfolio(Base):
    __tablename__ = 'crypto_portfolio'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    crypto_symbol = Column(String(10), ForeignKey('crypto.symbol'), nullable=False)
    
    # Количество
    quantity = Column(Float, default=0)
    avg_buy_price = Column(Float, default=0)
    
    # Время
    bought_at = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ============================================================================
# 🔄 ТРАНЗАКЦИИ
# ============================================================================

class Transaction(Base):
    __tablename__ = 'transactions'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Тип транзакции
    type = Column(String(50), nullable=False)  # earn, spend, transfer, donate
    category = Column(String(50), nullable=False)  # work, mine, casino, shop, etc.
    
    # Сумма
    amount = Column(BigInteger, nullable=False)
    currency = Column(String(10), default="coins")  # coins, gems, donate_coins
    
    # Описание
    description = Column(Text, nullable=True)
    
    # Время
    created_at = Column(DateTime, default=datetime.utcnow)

# ============================================================================
# ⚙️ НАСТРОЙКИ ИГРЫ (АДМИН ПАНЕЛЬ)
# ============================================================================

class GameSetting(Base):
    __tablename__ = 'game_settings'
    
    id = Column(Integer, primary_key=True)
    setting_key = Column(String(100), unique=True, nullable=False)
    setting_value = Column(Text, nullable=False)
    setting_type = Column(String(20), default="string")  # string, int, float, bool, json
    
    # Описание
    description = Column(Text, nullable=True)
    
    # Время
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = Column(BigInteger, nullable=True)  # admin telegram_id

# ============================================================================
# 📜 ЛОГИ АДМИНА
# ============================================================================

class AdminLog(Base):
    __tablename__ = 'admin_logs'
    
    id = Column(Integer, primary_key=True)
    admin_id = Column(BigInteger, nullable=False)
    action = Column(String(100), nullable=False)
    target_user_id = Column(BigInteger, nullable=True)
    details = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

# ============================================================================
# 🎉 АКТИВНЫЕ ИВЕНТЫ
# ============================================================================

class ActiveEvent(Base):
    __tablename__ = 'active_events'
    
    id = Column(Integer, primary_key=True)
    event_type = Column(String(50), nullable=False)
    event_name = Column(String(100), nullable=False)
    
    # Параметры
    multiplier = Column(Float, default=1.0)
    
    # Время
    started_at = Column(DateTime, default=datetime.utcnow)
    ends_at = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)
    
    # Создатель
    created_by = Column(BigInteger, nullable=False)

# ============================================================================
# БАЗА ДАННЫХ КЛАСС
# ============================================================================

class Database:
    def __init__(self, db_url):
        self.engine = create_async_engine(db_url, echo=False)
        self.async_session = sessionmaker(
            bind=self.engine, class_=AsyncSession, expire_on_commit=False
        )
    
    async def create_tables(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    
    async def get_session(self) -> AsyncSession:
        async with self.async_session() as session:
            yield session
    
    async def add_user(self, telegram_id: int, username: str = None, 
                       first_name: str = None, last_name: str = None):
        async with self.async_session() as session:
            user = User(
                telegram_id=telegram_id,
                username=username,
                first_name=first_name,
                last_name=last_name
            )
            session.add(user)
            await session.commit()
            await session.refresh(user)
            return user
    
    async def get_user(self, telegram_id: int) -> User:
        async with self.async_session() as session:
            result = await session.execute(
                User.__table__.select().where(User.telegram_id == telegram_id)
            )
            return result.fetchone()
    
    async def update_user_balance(self, telegram_id: int, amount: int):
        async with self.async_session() as session:
            await session.execute(
                User.__table__.update()
                .where(User.telegram_id == telegram_id)
                .values(balance=User.balance + amount)
            )
            await session.commit()

print("✅ Модели базы данных загружены!")
print(f"📊 Таблиц: {len(Base.metadata.tables)}")
