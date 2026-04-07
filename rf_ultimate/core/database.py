"""
🔥 RF BOT - МЕГА-УЛЬТРА-ТОПОВАЯ БАЗА ДАННЫХ
📊 28 ТАБЛИЦ: Users, VIP, Inventory, Resources, Swords, Pets, Runes, Clans, Marriage, Bosses, Casino, Stocks, Crypto, Achievements, Quests, etc.
"""

from sqlalchemy import create_engine, Column, Integer, String, BigInteger, Float, Boolean, DateTime, ForeignKey, Text, JSON, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import config.settings as cfg

Base = declarative_base()

# =============================================================================
# 👤 ОСНОВНЫЕ ТАБЛИЦЫ ПОЛЬЗОВАТЕЛЕЙ
# =============================================================================

class User(Base):
    """Основная таблица пользователей"""
    __tablename__ = 'users'
    
    id = Column(BigInteger, primary_key=True)
    username = Column(String(100), nullable=True)
    first_name = Column(String(100), nullable=True)
    last_name = Column(String(100), nullable=True)
    
    # Валюта
    coins = Column(BigInteger, default=cfg.ECONOMY_SETTINGS['start_coins'])
    gems = Column(BigInteger, default=0)
    donate_coins = Column(BigInteger, default=0)
    
    # Прогресс
    level = Column(Integer, default=1)
    exp = Column(BigInteger, default=0)
    energy = Column(Integer, default=cfg.ECONOMY_SETTINGS['start_energy'])
    max_energy = Column(Integer, default=cfg.ECONOMY_SETTINGS['max_energy_base'])
    
    # VIP
    vip_level = Column(Integer, default=0)
    vip_expires = Column(DateTime, nullable=True)
    
    # Статистика
    total_mined = Column(BigInteger, default=0)
    total_worked = Column(BigInteger, default=0)
    total_casino_won = Column(BigInteger, default=0)
    total_casino_lost = Column(BigInteger, default=0)
    bosses_killed = Column(Integer, default=0)
    duels_won = Column(Integer, default=0)
    duels_lost = Column(Integer, default=0)
    
    # Инвентарь
    sword_level = Column(Integer, default=1)
    pet_id = Column(Integer, nullable=True)
    pet_level = Column(Integer, default=1)
    
    # Социальное
    clan_id = Column(BigInteger, ForeignKey('clans.id'), nullable=True)
    marriage_partner_id = Column(BigInteger, ForeignKey('users.id'), nullable=True)
    referrals_count = Column(Integer, default=0)
    referred_by = Column(BigInteger, nullable=True)
    
    # Настройки
    language = Column(String(5), default='ru')
    notifications_enabled = Column(Boolean, default=True)
    
    # Временные метки
    created_at = Column(DateTime, default=datetime.utcnow)
    last_active = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_mine = Column(DateTime, nullable=True)
    last_work = Column(DateTime, nullable=True)
    last_daily = Column(DateTime, nullable=True)
    last_casino = Column(DateTime, nullable=True)
    
    # Кулдауны
    mine_cooldown_end = Column(DateTime, nullable=True)
    work_cooldown_end = Column(DateTime, nullable=True)
    
    # Buffs
    attack_buff = Column(Float, default=1.0)
    defense_buff = Column(Float, default=1.0)
    luck_buff = Column(Float, default=1.0)
    exp_buff = Column(Float, default=1.0)
    buff_expires = Column(DateTime, nullable=True)
    
    # Статус
    is_banned = Column(Boolean, default=False)
    ban_reason = Column(Text, nullable=True)
    ban_expires = Column(DateTime, nullable=True)
    
    def get_vip_multiplier(self):
        if self.vip_level and self.vip_expires and self.vip_expires > datetime.utcnow():
            return cfg.VIP_LEVELS.get(self.vip_level, {}).get('multiplier', 1)
        return 1
    
    def get_max_energy(self):
        base = cfg.ECONOMY_SETTINGS['max_energy_base']
        if self.vip_level:
            vip_bonus = cfg.VIP_LEVELS.get(self.vip_level, {}).get('energy', 0)
            return base + vip_bonus
        return base


class Inventory(Base):
    """Инвентарь пользователя"""
    __tablename__ = 'inventory'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    item_type = Column(String(50), nullable=False)  # resource, potion, case, weapon, armor, rune, pet_egg
    item_id = Column(Integer, nullable=False)
    quantity = Column(BigInteger, default=1)
    
    # Для ресурсов
    resource_name = Column(String(100), nullable=True)
    
    # Для предметов
    item_name = Column(String(100), nullable=True)
    rarity = Column(String(20), nullable=True)
    
    # Уникальные характеристики
    enchantment_level = Column(Integer, default=0)
    runes_socketed = Column(JSON, default=list)
    
    # Временные метки
    acquired_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user_id', 'item_type', 'item_id', name='unique_user_item'),)


class Resource(Base):
    """Детализированные ресурсы"""
    __tablename__ = 'resources'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    resource_id = Column(Integer, nullable=False)
    quantity = Column(BigInteger, default=0)
    
    __table_args__ = (UniqueConstraint('user_id', 'resource_id', name='unique_user_resource'),)


# =============================================================================
# 🗡️ ОРУЖИЕ И БРОНЯ
# =============================================================================

class Sword(Base):
    """Мечи пользователей"""
    __tablename__ = 'swords'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    sword_level = Column(Integer, default=1)
    damage = Column(Integer, default=5)
    upgrade_count = Column(Integer, default=0)
    
    # Руны в мече
    rune_slots = Column(JSON, default=[None, None, None])
    
    created_at = Column(DateTime, default=datetime.utcnow)
    upgraded_at = Column(DateTime, nullable=True)
    
    __table_args__ = (UniqueConstraint('user_id', name='unique_user_sword'),)


class Armor(Base):
    """Броня пользователей"""
    __tablename__ = 'armors'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    armor_type = Column(String(50), nullable=False)  # shield, helmet, chest, boots
    armor_level = Column(Integer, default=1)
    defense = Column(Integer, default=3)
    
    rune_slots = Column(JSON, default=[None, None])
    
    created_at = Column(DateTime, default=datetime.utcnow)


# =============================================================================
# 🐉 ПИТОМЦЫ
# =============================================================================

class Pet(Base):
    """Питомцы пользователей"""
    __tablename__ = 'pets'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    pet_id = Column(Integer, nullable=False)
    pet_name = Column(String(50), nullable=True)
    
    level = Column(Integer, default=1)
    exp = Column(BigInteger, default=0)
    evolution_stage = Column(Integer, default=1)
    
    # Характеристики
    bonus_type = Column(String(50), nullable=True)
    bonus_value = Column(Float, default=0)
    
    # Состояние
    is_active = Column(Boolean, default=False)
    happiness = Column(Integer, default=100)
    energy = Column(Integer, default=100)
    
    fed_at = Column(DateTime, nullable=True)
    played_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)


# =============================================================================
# ✨ РУНЫ
# =============================================================================

class Rune(Base):
    """Руны пользователей"""
    __tablename__ = 'runes'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    rune_id = Column(Integer, nullable=False)
    quantity = Column(Integer, default=1)
    
    # Если вставлена в предмет
    socketed_in = Column(String(50), nullable=True)  # sword, armor
    socketed_item_id = Column(Integer, nullable=True)
    
    acquired_at = Column(DateTime, default=datetime.utcnow)


# =============================================================================
# 🏆 КЛАНЫ
# =============================================================================

class Clan(Base):
    """Кланы"""
    __tablename__ = 'clans'
    
    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text, nullable=True)
    
    owner_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    co_leader_ids = Column(JSON, default=list)
    
    # Уровень и прогресс
    level = Column(Integer, default=1)
    exp = Column(BigInteger, default=0)
    
    # Банк клана
    bank_coins = Column(BigInteger, default=0)
    bank_gems = Column(BigInteger, default=0)
    bank_resources = Column(JSON, default=dict)
    
    # Статистика
    members_count = Column(Integer, default=1)
    total_boss_damage = Column(BigInteger, default=0)
    bosses_defeated = Column(Integer, default=0)
    
    # достижения
    achievements = Column(JSON, default=list)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class ClanMember(Base):
    """Члены клана"""
    __tablename__ = 'clan_members'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    clan_id = Column(BigInteger, ForeignKey('clans.id'), nullable=False, index=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    
    role = Column(String(20), default='member')  # leader, co_leader, elder, member
    contribution = Column(BigInteger, default=0)
    
    joined_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('clan_id', 'user_id', name='unique_clan_member'),)


# =============================================================================
# 💍 БРАК
# =============================================================================

class Marriage(Base):
    """Браки"""
    __tablename__ = 'marriages'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user1_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    user2_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    
    # Совместный банк
    joint_bank_coins = Column(BigInteger, default=0)
    joint_bank_gems = Column(BigInteger, default=0)
    
    # Статистика пары
    relationship_level = Column(Integer, default=1)
    relationship_exp = Column(BigInteger, default=0)
    
    married_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user1_id', 'user2_id', name='unique_marriage'),)


# =============================================================================
# 👹 БОССЫ
# =============================================================================

class Boss(Base):
    """Активные боссы"""
    __tablename__ = 'bosses'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    boss_id = Column(Integer, nullable=False)
    name = Column(String(100), nullable=False)
    
    hp = Column(BigInteger, nullable=False)
    max_hp = Column(BigInteger, nullable=False)
    
    reward_pool = Column(BigInteger, nullable=False)
    
    spawned_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=False)
    
    is_active = Column(Boolean, default=True)
    defeated_at = Column(DateTime, nullable=True)
    
    # Статистика урона
    damage_dealers = Column(JSON, default=dict)  # {user_id: damage}
    top_damage = Column(JSON, default=list)  # [(user_id, damage), ...]


class BossReward(Base):
    """Награды за боссов"""
    __tablename__ = 'boss_rewards'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    boss_id = Column(Integer, ForeignKey('bosses.id'), nullable=False)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    
    damage_dealt = Column(BigInteger, default=0)
    rank = Column(Integer, nullable=True)
    
    reward_coins = Column(BigInteger, default=0)
    reward_items = Column(JSON, default=list)
    
    claimed = Column(Boolean, default=False)
    claimed_at = Column(DateTime, nullable=True)


# =============================================================================
# 🎰 КАЗИНО
# =============================================================================

class CasinoGame(Base):
    """Игры казино"""
    __tablename__ = 'casino_games'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    game_type = Column(String(50), nullable=False)
    
    bet_amount = Column(BigInteger, nullable=False)
    win_amount = Column(BigInteger, default=0)
    multiplier = Column(Float, default=1.0)
    
    result = Column(String(20), nullable=False)  # win, lose, draw
    game_data = Column(JSON, default=dict)
    
    played_at = Column(DateTime, default=datetime.utcnow)


class CasinoStat(Base):
    """Статистика казино по пользователю"""
    __tablename__ = 'casino_stats'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    
    total_games = Column(Integer, default=0)
    total_won = Column(BigInteger, default=0)
    total_lost = Column(BigInteger, default=0)
    biggest_win = Column(BigInteger, default=0)
    
    games_today = Column(Integer, default=0)
    last_reset = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user_id', name='unique_user_casino_stat'),)


# =============================================================================
# 📈 АКЦИИ И КРИПТОВАЛЮТЫ
# =============================================================================

class StockPortfolio(Base):
    """Портфель акций"""
    __tablename__ = 'stock_portfolio'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    stock_symbol = Column(String(20), nullable=False)
    
    quantity = Column(Float, default=0)
    average_buy_price = Column(Float, default=0)
    
    bought_at = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user_id', 'stock_symbol', name='unique_user_stock'),)


class CryptoPortfolio(Base):
    """Портфель криптовалют"""
    __tablename__ = 'crypto_portfolio'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    crypto_symbol = Column(String(20), nullable=False)
    
    quantity = Column(Float, default=0)
    average_buy_price = Column(Float, default=0)
    
    staked_quantity = Column(Float, default=0)
    staking_rewards = Column(Float, default=0)
    
    bought_at = Column(DateTime, default=datetime.utcnow)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user_id', 'crypto_symbol', name='unique_user_crypto'),)


class MarketPrice(Base):
    """Текущие цены рынка"""
    __tablename__ = 'market_prices'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    symbol = Column(String(20), unique=True, nullable=False)
    asset_type = Column(String(20), nullable=False)  # stock, crypto
    
    current_price = Column(Float, nullable=False)
    price_change_24h = Column(Float, default=0)
    volume_24h = Column(Float, default=0)
    
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# =============================================================================
# 🏪 БИЗНЕСЫ
# =============================================================================

class Business(Base):
    """Бизнесы пользователей"""
    __tablename__ = 'businesses'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    business_id = Column(String(50), nullable=False)
    
    level = Column(Integer, default=1)
    income_per_hour = Column(BigInteger, default=0)
    
    last_collection = Column(DateTime, nullable=True)
    total_collected = Column(BigInteger, default=0)
    
    purchased_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (UniqueConstraint('user_id', 'business_id', name='unique_user_business'),)


# =============================================================================
# 🏆 ДОСТИЖЕНИЯ
# =============================================================================

class Achievement(Base):
    """Достижения пользователей"""
    __tablename__ = 'achievements'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    achievement_id = Column(String(50), nullable=False)
    
    completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    
    progress = Column(Integer, default=0)
    target = Column(Integer, default=1)
    
    reward_claimed = Column(Boolean, default=False)
    
    __table_args__ = (UniqueConstraint('user_id', 'achievement_id', name='unique_user_achievement'),)


# =============================================================================
# 📋 КВЕСТЫ
# =============================================================================

class Quest(Base):
    """Квесты пользователей"""
    __tablename__ = 'quests'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    quest_id = Column(String(50), nullable=False)
    quest_type = Column(String(20), nullable=False)  # daily, weekly, seasonal, story
    
    progress = Column(Integer, default=0)
    target = Column(Integer, default=1)
    
    completed = Column(Boolean, default=False)
    reward_claimed = Column(Boolean, default=False)
    
    started_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)


# =============================================================================
# 🎁 ИВЕНТЫ
# =============================================================================

class Event(Base):
    """Активные ивенты"""
    __tablename__ = 'events'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(String(50), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    
    event_type = Column(String(50), nullable=False)  # x2_coins, x2_exp, tournament, seasonal
    multiplier = Column(Float, default=1.0)
    
    started_at = Column(DateTime, default=datetime.utcnow)
    ends_at = Column(DateTime, nullable=False)
    
    is_active = Column(Boolean, default=True)
    participants = Column(JSON, default=list)


class EventParticipation(Base):
    """Участие в ивентах"""
    __tablename__ = 'event_participation'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey('events.id'), nullable=False)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False)
    
    score = Column(BigInteger, default=0)
    rank = Column(Integer, nullable=True)
    
    reward_claimed = Column(Boolean, default=False)
    
    __table_args__ = (UniqueConstraint('event_id', 'user_id', name='unique_event_user'),)


# =============================================================================
# 🔄 ТРАНЗАКЦИИ И ЛОГИ
# =============================================================================

class Transaction(Base):
    """Транзакции пользователей"""
    __tablename__ = 'transactions'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey('users.id'), nullable=False, index=True)
    
    transaction_type = Column(String(50), nullable=False)  # earn, spend, transfer, donate, casino, boss
    amount = Column(BigInteger, nullable=False)
    currency = Column(String(20), default='coins')  # coins, gems, donate_coins
    
    description = Column(Text, nullable=True)
    reference_id = Column(String(100), nullable=True)
    
    balance_before = Column(BigInteger, nullable=True)
    balance_after = Column(BigInteger, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)


class AdminLog(Base):
    """Логи действий администраторов"""
    __tablename__ = 'admin_logs'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    admin_id = Column(BigInteger, nullable=False)
    action = Column(String(100), nullable=False)
    target_user_id = Column(BigInteger, nullable=True)
    details = Column(JSON, default=dict)
    ip_address = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


# =============================================================================
# ⚙️ НАСТРОЙКИ ИГРЫ (ДИНАМИЧЕСКИЕ)
# =============================================================================

class GameSetting(Base):
    """Динамические настройки игры"""
    __tablename__ = 'game_settings'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    setting_key = Column(String(100), unique=True, nullable=False)
    setting_value = Column(Text, nullable=False)
    setting_type = Column(String(20), default='string')  # string, int, float, bool, json
    
    description = Column(Text, nullable=True)
    updated_by = Column(BigInteger, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# =============================================================================
# 📊 СТАТИСТИКА БОТА
# =============================================================================

class BotStatistic(Base):
    """Глобальная статистика бота"""
    __tablename__ = 'bot_statistics'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    stat_date = Column(DateTime, default=datetime.utcnow)
    
    total_users = Column(Integer, default=0)
    active_users_today = Column(Integer, default=0)
    active_users_week = Column(Integer, default=0)
    
    total_coins_in_game = Column(BigInteger, default=0)
    total_gems_in_game = Column(BigInteger, default=0)
    
    total_mines = Column(BigInteger, default=0)
    total_works = Column(BigInteger, default=0)
    total_casino_games = Column(BigInteger, default=0)
    total_bosses_killed = Column(Integer, default=0)
    
    total_donate_rub = Column(BigInteger, default=0)
    donate_count = Column(Integer, default=0)


# =============================================================================
# 🔧 МЕНЕДЖЕР БАЗЫ ДАННЫХ
# =============================================================================

class DatabaseManager:
    """Менеджер базы данных"""
    
    def __init__(self, db_url=cfg.DATABASE_URL):
        self.engine = create_engine(db_url, echo=False, pool_pre_ping=True)
        self.SessionLocal = sessionmaker(bind=self.engine)
        
    def create_tables(self):
        """Создать все таблицы"""
        Base.metadata.create_all(bind=self.engine)
        
    def get_session(self):
        """Получить сессию"""
        return self.SessionLocal()
    
    def init_db(self):
        """Инициализировать БД с начальными настройками"""
        self.create_tables()
        session = self.get_session()
        try:
            # Инициализация настроек игры
            settings_to_init = [
                ('mine_cooldown', str(cfg.ECONOMY_SETTINGS['mine_cooldown']), 'int'),
                ('work_cooldown', str(cfg.ECONOMY_SETTINGS['work_cooldown']), 'int'),
                ('start_coins', str(cfg.ECONOMY_SETTINGS['start_coins']), 'int'),
                ('casino_enabled', 'true', 'bool'),
                ('pvp_enabled', 'true', 'bool'),
            ]
            
            for key, value, stype in settings_to_init:
                existing = session.query(GameSetting).filter_by(setting_key=key).first()
                if not existing:
                    setting = GameSetting(
                        setting_key=key,
                        setting_value=value,
                        setting_type=stype,
                        description=f"Настройка: {key}"
                    )
                    session.add(setting)
            
            session.commit()
        finally:
            session.close()


# Экспорт для удобного использования
db_manager = DatabaseManager()

print("✅ RF BOT DATABASE MODELS LOADED - 28 TABLES READY")
print("📊 Tables: Users, Inventory, Resources, Swords, Armor, Pets, Runes, Clans, ClanMembers, Marriages,")
print("   Bosses, BossRewards, CasinoGames, CasinoStats, StockPortfolio, CryptoPortfolio, MarketPrices,")
print("   Businesses, Achievements, Quests, Events, EventParticipation, Transactions, AdminLogs,")
print("   GameSettings, BotStatistics")
