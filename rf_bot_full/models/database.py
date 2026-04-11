# RF Bot - Модели базы данных
# Полная схема БД для всех систем игры

from sqlalchemy import Column, Integer, String, BigInteger, Boolean, Float, DateTime, ForeignKey, Text, JSON, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from sqlalchemy import create_engine
from datetime import datetime
import json

Base = declarative_base()

class User(Base):
    """Основная таблица пользователей"""
    __tablename__ = 'users'
    
    id = Column(BigInteger, primary_key=True)
    username = Column(String(100), nullable=True)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    
    # Валюты
    coins = Column(BigInteger, default=1_000_000)
    diamonds = Column(BigInteger, default=0)
    donate_coins = Column(BigInteger, default=0)
    
    # Статистика
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    energy = Column(Integer, default=100)
    max_energy = Column(Integer, default=100)
    
    # VIP статус
    vip_level = Column(Integer, default=0)
    vip_expires = Column(DateTime, nullable=True)
    
    # Инвентарь и экипировка
    sword_level = Column(Integer, default=1)
    equipped_pet_id = Column(Integer, nullable=True)
    equipped_runes = Column(JSON, default=list)
    
    # Время последнего действия
    last_mine_time = Column(DateTime, nullable=True)
    last_work_time = Column(DateTime, nullable=True)
    last_daily_time = Column(DateTime, nullable=True)
    last_casino_time = Column(DateTime, nullable=True)
    last_boss_time = Column(DateTime, nullable=True)
    
    # Социальные связи
    clan_id = Column(Integer, ForeignKey('clans.id'), nullable=True)
    marriage_partner_id = Column(BigInteger, ForeignKey('users.id'), nullable=True)
    friends = Column(JSON, default=list)
    
    # Статус
    is_banned = Column(Boolean, default=False)
    ban_reason = Column(String(500), nullable=True)
    ban_expires = Column(DateTime, nullable=True)
    is_admin = Column(Boolean, default=False)
    
    # Дата регистрации
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Связи
    inventory = relationship("Inventory", back_populates="user", cascade="all, delete-orphan")
    resources = relationship("Resource", back_populates="user", cascade="all, delete-orphan")
    businesses = relationship("Business", back_populates="user", cascade="all, delete-orphan")
    pets = relationship("Pet", back_populates="user", cascade="all, delete-orphan")
    achievements = relationship("Achievement", back_populates="user", cascade="all, delete-orphan")
    quests = relationship("Quest", back_populates="user", cascade="all, delete-orphan")


class Inventory(Base):
    """Инвентарь предметов"""
    __tablename__ = 'inventory'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    item_type = Column(String(50))  # potion, case, weapon, armor, rune, pet_egg
    item_id = Column(String(100))
    item_name = Column(String(200))
    quantity = Column(Integer, default=1)
    rarity = Column(String(20))  # common, rare, epic, legendary, mythic, divine, absolute
    
    # Характеристики предмета
    stats = Column(JSON, default=dict)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="inventory")


class Resource(Base):
    """Ресурсы игрока из шахты"""
    __tablename__ = 'resources'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    resource_id = Column(Integer)
    resource_name = Column(String(100))
    quantity = Column(BigInteger, default=0)
    
    user = relationship("User", back_populates="resources")


class Business(Base):
    """Бизнесы игрока"""
    __tablename__ = 'businesses'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    business_id = Column(String(50))
    business_name = Column(String(200))
    level = Column(Integer, default=1)
    income_per_hour = Column(BigInteger)
    last_collect_time = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    
    user = relationship("User", back_populates="businesses")


class Pet(Base):
    """Питомцы игрока"""
    __tablename__ = 'pets'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    pet_id = Column(Integer)
    pet_name = Column(String(100))
    rarity = Column(String(20))
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    bonus_type = Column(String(50))
    bonus_value = Column(Integer, default=0)
    is_equipped = Column(Boolean, default=False)
    
    # Эволюция
    evolution_stage = Column(Integer, default=1)
    max_evolution = Column(Integer, default=5)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="pets")


class Achievement(Base):
    """Достижения игрока"""
    __tablename__ = 'achievements'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    achievement_id = Column(String(100))
    achievement_name = Column(String(200))
    category = Column(String(50))
    progress = Column(Integer, default=0)
    target = Column(Integer)
    is_completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    reward_claimed = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="achievements")


class Quest(Base):
    """Квесты игрока"""
    __tablename__ = 'quests'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    
    quest_id = Column(String(100))
    quest_name = Column(String(200))
    quest_type = Column(String(20))  # daily, weekly, seasonal, story
    description = Column(Text)
    progress = Column(Integer, default=0)
    target = Column(Integer)
    is_completed = Column(Boolean, default=False)
    reward_coins = Column(BigInteger, default=0)
    reward_xp = Column(BigInteger, default=0)
    reward_items = Column(JSON, default=list)
    completed_at = Column(DateTime, nullable=True)
    expires_at = Column(DateTime, nullable=True)
    
    user = relationship("User", back_populates="quests")


class Clan(Base):
    """Кланы"""
    __tablename__ = 'clans'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True)
    description = Column(Text, nullable=True)
    
    leader_id = Column(BigInteger, ForeignKey('users.id'))
    co_leaders = Column(JSON, default=list)
    members_count = Column(Integer, default=1)
    max_members = Column(Integer, default=50)
    
    # Клановые ресурсы
    clan_coins = Column(BigInteger, default=0)
    clan_xp = Column(BigInteger, default=0)
    clan_level = Column(Integer, default=1)
    
    # Статистика
    total_boss_kills = Column(Integer, default=0)
    total_raids_won = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    members = relationship("User", back_populates="clan")


class Marriage(Base):
    """Браки между игроками"""
    __tablename__ = 'marriages'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user1_id = Column(BigInteger, ForeignKey('users.id'))
    user2_id = Column(BigInteger, ForeignKey('users.id'))
    
    wedding_date = Column(DateTime, default=datetime.utcnow)
    love_points = Column(Integer, default=0)
    joint_bank = Column(BigInteger, default=0)
    
    is_active = Column(Boolean, default=True)
    divorced_at = Column(DateTime, nullable=True)


class Boss(Base):
    """Активные боссы"""
    __tablename__ = 'bosses'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    boss_id = Column(Integer)
    boss_name = Column(String(200))
    
    current_hp = Column(BigInteger)
    max_hp = Column(BigInteger)
    
    reward_pool = Column(BigInteger)
    hit_reward = Column(BigInteger)
    top1_reward = Column(BigInteger)
    
    spawned_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    # Участники рейда
    participants = Column(JSON, default=list)  # [{user_id, damage, hits}]
    killer_id = Column(BigInteger, nullable=True)


class BossDamage(Base):
    """Урон по боссам"""
    __tablename__ = 'boss_damage'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    boss_id = Column(Integer, ForeignKey('bosses.id'))
    user_id = Column(BigInteger)
    
    total_damage = Column(BigInteger, default=0)
    hits_count = Column(Integer, default=0)
    last_hit_time = Column(DateTime, default=datetime.utcnow)


class CasinoLog(Base):
    """Лог игр казино"""
    __tablename__ = 'casino_logs'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    
    game_id = Column(Integer)
    game_name = Column(String(100))
    
    bet_amount = Column(BigInteger)
    win_amount = Column(BigInteger, default=0)
    is_win = Column(Boolean, default=False)
    
    played_at = Column(DateTime, default=datetime.utcnow)


class AuctionItem(Base):
    """Аукционные предметы"""
    __tablename__ = 'auction_items'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    seller_id = Column(BigInteger)
    
    item_type = Column(String(50))
    item_id = Column(String(100))
    item_name = Column(String(200))
    quantity = Column(Integer, default=1)
    stats = Column(JSON, default=dict)
    
    start_price = Column(BigInteger)
    current_bid = Column(BigInteger)
    highest_bidder_id = Column(BigInteger, nullable=True)
    
    auction_start = Column(DateTime, default=datetime.utcnow)
    auction_end = Column(DateTime)
    is_sold = Column(Boolean, default=False)
    sold_to_id = Column(BigInteger, nullable=True)
    final_price = Column(BigInteger, nullable=True)


class Stock(Base):
    """Акции на бирже"""
    __tablename__ = 'stocks'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    stock_symbol = Column(String(10), unique=True)
    company_name = Column(String(200))
    
    current_price = Column(Float)
    price_change = Column(Float, default=0.0)
    market_cap = Column(Float)
    volume = Column(BigInteger, default=0)
    
    updated_at = Column(DateTime, default=datetime.utcnow)


class UserStock(Base):
    """Акции игроков"""
    __tablename__ = 'user_stocks'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    stock_id = Column(Integer, ForeignKey('stocks.id'))
    
    quantity = Column(Integer, default=0)
    avg_buy_price = Column(Float, default=0.0)
    total_invested = Column(Float, default=0.0)
    
    bought_at = Column(DateTime, default=datetime.utcnow)


class CryptoCurrency(Base):
    """Криптовалюты"""
    __tablename__ = 'crypto_currencies'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    symbol = Column(String(10), unique=True)
    name = Column(String(100))
    
    current_price = Column(Float)
    price_change_24h = Column(Float, default=0.0)
    market_cap = Column(Float)
    
    updated_at = Column(DateTime, default=datetime.utcnow)


class UserCrypto(Base):
    """Криптовалюты игроков"""
    __tablename__ = 'user_crypto'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    crypto_id = Column(Integer, ForeignKey('crypto_currencies.id'))
    
    quantity = Column(Float, default=0.0)
    avg_buy_price = Column(Float, default=0.0)
    staked_amount = Column(Float, default=0.0)
    staking_rewards = Column(Float, default=0.0)
    
    bought_at = Column(DateTime, default=datetime.utcnow)


class Event(Base):
    """Активные ивенты"""
    __tablename__ = 'events'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_name = Column(String(200))
    event_type = Column(String(50))  # x2_coins, x2_xp, tournament, seasonal
    
    multiplier = Column(Float, default=1.0)
    description = Column(Text)
    
    started_at = Column(DateTime, default=datetime.utcnow)
    ends_at = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    participants = Column(JSON, default=list)
    rewards = Column(JSON, default=dict)


class Tournament(Base):
    """Турниры"""
    __tablename__ = 'tournaments'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    tournament_name = Column(String(200))
    tournament_type = Column(String(50))  # duel, mine, work, casino
    
    prize_pool = Column(BigInteger)
    entry_fee = Column(BigInteger, default=0)
    
    started_at = Column(DateTime, default=datetime.utcnow)
    ends_at = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    participants = Column(JSON, default=list)
    standings = Column(JSON, default=list)
    winners = Column(JSON, default=list)


class Referral(Base):
    """Реферальная система"""
    __tablename__ = 'referrals'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    referrer_id = Column(BigInteger)
    referred_id = Column(BigInteger, unique=True)
    
    referred_at = Column(DateTime, default=datetime.utcnow)
    bonus_claimed = Column(Boolean, default=False)
    total_earned = Column(BigInteger, default=0)


class DailyReward(Base):
    """Ежедневные награды"""
    __tablename__ = 'daily_rewards'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    
    streak_days = Column(Integer, default=0)
    last_claim_date = Column(Date, nullable=True)
    total_claimed = Column(BigInteger, default=0)


class GameSetting(Base):
    """Настройки игры (для админки)"""
    __tablename__ = 'game_settings'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    setting_key = Column(String(100), unique=True)
    setting_value = Column(Text)
    setting_type = Column(String(20))  # int, float, str, bool, json
    
    description = Column(Text, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = Column(BigInteger, nullable=True)


class AdminLog(Base):
    """Лог действий администраторов"""
    __tablename__ = 'admin_logs'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    admin_id = Column(BigInteger)
    
    action_type = Column(String(50))
    target_user_id = Column(BigInteger, nullable=True)
    details = Column(JSON, default=dict)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class SystemStats(Base):
    """Системная статистика"""
    __tablename__ = 'system_stats'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    stat_date = Column(Date, default=datetime.utcnow().date())
    
    total_users = Column(Integer, default=0)
    active_users = Column(Integer, default=0)
    new_users = Column(Integer, default=0)
    
    total_coins = Column(BigInteger, default=0)
    total_diamonds = Column(BigInteger, default=0)
    total_donate = Column(Float, default=0.0)
    
    games_played = Column(Integer, default=0)
    bosses_killed = Column(Integer, default=0)
    items_traded = Column(Integer, default=0)


def init_db(database_url: str = "sqlite:///rf_bot.db"):
    """Инициализация базы данных"""
    engine = create_engine(database_url, echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()


if __name__ == "__main__":
    # Создание таблиц при запуске
    session = init_db()
    print("✅ База данных успешно инициализирована!")
    print(f"📊 Создано {len(Base.metadata.tables)} таблиц:")
    for table in Base.metadata.tables:
        print(f"   - {table}")
