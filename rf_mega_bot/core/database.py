# RF BOT - MEGA ULTRA TOP VERSION
# Database Models

from sqlalchemy import create_engine, Column, Integer, String, BigInteger, Float, Boolean, ForeignKey, DateTime, Text, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

Base = declarative_base()

# =============================================================================
# USER MODEL
# =============================================================================
class User(Base):
    __tablename__ = 'users'
    
    id = Column(BigInteger, primary_key=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    
    # Currency
    coins = Column(BigInteger, default=1000000)
    gems = Column(BigInteger, default=0)
    donate_coins = Column(BigInteger, default=0)
    
    # Progress
    level = Column(Integer, default=1)
    xp = Column(BigInteger, default=0)
    energy = Column(Integer, default=100)
    
    # VIP
    vip_level = Column(Integer, default=0)
    vip_expires = Column(DateTime, nullable=True)
    
    # Equipment
    sword_level = Column(Integer, default=1)
    armor_level = Column(Integer, default=1)
    
    # Stats
    total_earned = Column(BigInteger, default=0)
    total_spent = Column(BigInteger, default=0)
    boss_damage = Column(BigInteger, default=0)
    casino_wins = Column(Integer, default=0)
    casino_losses = Column(Integer, default=0)
    work_count = Column(Integer, default=0)
    mine_count = Column(Integer, default=0)
    
    # Social
    clan_id = Column(Integer, ForeignKey('clans.id'), nullable=True)
    marriage_id = Column(BigInteger, ForeignKey('users.id'), nullable=True)
    referrals = Column(Integer, default=0)
    referred_by = Column(BigInteger, nullable=True)
    
    # Timers
    last_daily = Column(DateTime, nullable=True)
    last_mine = Column(DateTime, nullable=True)
    last_work = Column(DateTime, nullable=True)
    last_bonus = Column(DateTime, nullable=True)
    
    # Streaks
    daily_streak = Column(Integer, default=0)
    
    # Status
    is_banned = Column(Boolean, default=False)
    ban_reason = Column(Text, nullable=True)
    ban_until = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    inventory = relationship("Inventory", back_populates="user", cascade="all, delete-orphan")
    resources = relationship("Resource", back_populates="user", cascade="all, delete-orphan")
    businesses = relationship("Business", back_populates="user", cascade="all, delete-orphan")
    pets = relationship("Pet", back_populates="user", cascade="all, delete-orphan")
    runes = relationship("Rune", back_populates="user", cascade="all, delete-orphan")
    achievements = relationship("Achievement", back_populates="user", cascade="all, delete-orphan")
    quests = relationship("Quest", back_populates="user", cascade="all, delete-orphan")

# =============================================================================
# INVENTORY MODEL
# =============================================================================
class Inventory(Base):
    __tablename__ = 'inventory'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    item_type = Column(String(50))  # potion, weapon, armor, case, pet, rune
    item_id = Column(Integer)
    item_name = Column(String(255))
    quantity = Column(Integer, default=1)
    stats = Column(JSON, default={})
    
    user = relationship("User", back_populates="inventory")

# =============================================================================
# RESOURCE MODEL
# =============================================================================
class Resource(Base):
    __tablename__ = 'resources'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    resource_id = Column(Integer)
    resource_name = Column(String(255))
    quantity = Column(BigInteger, default=0)
    
    user = relationship("User", back_populates="resources")

# =============================================================================
# BUSINESS MODEL
# =============================================================================
class Business(Base):
    __tablename__ = 'businesses'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    business_id = Column(Integer)
    business_name = Column(String(255))
    level = Column(Integer, default=1)
    income_per_hour = Column(BigInteger)
    last_collect = Column(DateTime, nullable=True)
    
    user = relationship("User", back_populates="businesses")

# =============================================================================
# PET MODEL
# =============================================================================
class Pet(Base):
    __tablename__ = 'pets'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    pet_id = Column(Integer)
    pet_name = Column(String(255))
    level = Column(Integer, default=1)
    exp = Column(BigInteger, default=0)
    bonus_percent = Column(Float, default=0)
    is_equipped = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="pets")

# =============================================================================
# RUNE MODEL
# =============================================================================
class Rune(Base):
    __tablename__ = 'runes'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    rune_id = Column(Integer)
    rune_name = Column(String(255))
    stat_type = Column(String(50))
    stat_value = Column(Integer)
    is_socketed = Column(Boolean, default=False)
    socket_item_id = Column(Integer, nullable=True)
    
    user = relationship("User", back_populates="runes")

# =============================================================================
# ACHIEVEMENT MODEL
# =============================================================================
class Achievement(Base):
    __tablename__ = 'achievements'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    achievement_id = Column(Integer)
    achievement_name = Column(String(255))
    description = Column(Text)
    reward = Column(BigInteger)
    unlocked_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="achievements")

# =============================================================================
# QUEST MODEL
# =============================================================================
class Quest(Base):
    __tablename__ = 'quests'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, ForeignKey('users.id'))
    quest_id = Column(Integer)
    quest_name = Column(String(255))
    quest_type = Column(String(50))  # daily, weekly, seasonal
    target = Column(Integer)
    progress = Column(Integer, default=0)
    is_completed = Column(Boolean, default=False)
    is_claimed = Column(Boolean, default=False)
    expires_at = Column(DateTime)
    
    user = relationship("User", back_populates="quests")

# =============================================================================
# CLAN MODEL
# =============================================================================
class Clan(Base):
    __tablename__ = 'clans'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), unique=True)
    owner_id = Column(BigInteger, ForeignKey('users.id'))
    description = Column(Text, nullable=True)
    level = Column(Integer, default=1)
    exp = Column(BigInteger, default=0)
    members_count = Column(Integer, default=1)
    bank_coins = Column(BigInteger, default=0)
    bank_gems = Column(BigInteger, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    members = relationship("User", back_populates="clan")

# =============================================================================
# BOSS MODEL
# =============================================================================
class Boss(Base):
    __tablename__ = 'bosses'
    
    id = Column(Integer, primary_key=True)
    boss_id = Column(Integer)
    boss_name = Column(String(255))
    current_hp = Column(BigInteger)
    max_hp = Column(BigInteger)
    reward = Column(BigInteger)
    hit_reward = Column(BigInteger)
    top1_reward = Column(BigInteger)
    
    spawn_time = Column(DateTime, default=datetime.utcnow)
    expire_time = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    damage_log = relationship("BossDamage", back_populates="boss", cascade="all, delete-orphan")

# =============================================================================
# BOSS DAMAGE LOG MODEL
# =============================================================================
class BossDamage(Base):
    __tablename__ = 'boss_damage'
    
    id = Column(Integer, primary_key=True)
    boss_id = Column(Integer, ForeignKey('bosses.id'))
    user_id = Column(BigInteger)
    damage = Column(BigInteger)
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    boss = relationship("Boss", back_populates="damage_log")

# =============================================================================
# CASINO LOG MODEL
# =============================================================================
class CasinoLog(Base):
    __tablename__ = 'casino_logs'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    game_type = Column(String(50))
    bet_amount = Column(BigInteger)
    win_amount = Column(BigInteger, default=0)
    is_win = Column(Boolean, default=False)
    timestamp = Column(DateTime, default=datetime.utcnow)

# =============================================================================
# TRANSACTION LOG MODEL
# =============================================================================
class TransactionLog(Base):
    __tablename__ = 'transaction_logs'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    transaction_type = Column(String(50))  # earn, spend, trade, gift
    amount = Column(BigInteger)
    currency = Column(String(10))  # coins, gems, donate_coins
    description = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

# =============================================================================
# STOCK MODEL
# =============================================================================
class Stock(Base):
    __tablename__ = 'stocks'
    
    id = Column(Integer, primary_key=True)
    stock_id = Column(Integer)
    symbol = Column(String(10), unique=True)
    name = Column(String(255))
    current_price = Column(Float)
    previous_price = Column(Float)
    volatility = Column(Float)
    dividend_percent = Column(Float)
    last_update = Column(DateTime, default=datetime.utcnow)

# =============================================================================
# USER STOCK HOLDINGS MODEL
# =============================================================================
class UserStock(Base):
    __tablename__ = 'user_stocks'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    stock_id = Column(Integer)
    quantity = Column(Integer, default=0)
    average_buy_price = Column(Float, default=0)
    total_invested = Column(Float, default=0)

# =============================================================================
# CRYPTO MODEL
# =============================================================================
class Crypto(Base):
    __tablename__ = 'crypto'
    
    id = Column(Integer, primary_key=True)
    crypto_id = Column(Integer)
    symbol = Column(String(10), unique=True)
    name = Column(String(255))
    current_price = Column(Float)
    previous_price = Column(Float)
    volatility = Column(Float)
    mining_rate = Column(Float)
    last_update = Column(DateTime, default=datetime.utcnow)

# =============================================================================
# USER CRYPTO HOLDINGS MODEL
# =============================================================================
class UserCrypto(Base):
    __tablename__ = 'user_crypto'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger)
    crypto_id = Column(Integer)
    quantity = Column(Float, default=0)
    average_buy_price = Column(Float, default=0)
    total_invested = Column(Float, default=0)
    staked_quantity = Column(Float, default=0)

# =============================================================================
# AUCTION LISTING MODEL
# =============================================================================
class AuctionListing(Base):
    __tablename__ = 'auction_listings'
    
    id = Column(Integer, primary_key=True)
    seller_id = Column(BigInteger)
    item_type = Column(String(50))
    item_id = Column(Integer)
    item_name = Column(String(255))
    item_stats = Column(JSON, default={})
    starting_price = Column(BigInteger)
    current_bid = Column(BigInteger)
    highest_bidder = Column(BigInteger, nullable=True)
    buyout_price = Column(BigInteger, nullable=True)
    
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime)
    is_sold = Column(Boolean, default=False)
    is_cancelled = Column(Boolean, default=False)

# =============================================================================
# TOURNAMENT MODEL
# =============================================================================
class Tournament(Base):
    __tablename__ = 'tournaments'
    
    id = Column(Integer, primary_key=True)
    tournament_type = Column(String(50))  # duel, mine, work, casino
    name = Column(String(255))
    prize_pool = Column(BigInteger)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    participants = relationship("TournamentParticipant", back_populates="tournament", cascade="all, delete-orphan")

# =============================================================================
# TOURNAMENT PARTICIPANT MODEL
# =============================================================================
class TournamentParticipant(Base):
    __tablename__ = 'tournament_participants'
    
    id = Column(Integer, primary_key=True)
    tournament_id = Column(Integer, ForeignKey('tournaments.id'))
    user_id = Column(BigInteger)
    score = Column(BigInteger, default=0)
    rank = Column(Integer, nullable=True)
    prize = Column(BigInteger, default=0)
    
    tournament = relationship("Tournament", back_populates="participants")

# =============================================================================
# SEASON MODEL
# =============================================================================
class Season(Base):
    __tablename__ = 'seasons'
    
    id = Column(Integer, primary_key=True)
    season_number = Column(Integer)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    is_active = Column(Boolean, default=True)
    
    leaderboard = relationship("SeasonLeaderboard", back_populates="season", cascade="all, delete-orphan")

# =============================================================================
# SEASON LEADERBOARD MODEL
# =============================================================================
class SeasonLeaderboard(Base):
    __tablename__ = 'season_leaderboard'
    
    id = Column(Integer, primary_key=True)
    season_id = Column(Integer, ForeignKey('seasons.id'))
    user_id = Column(BigInteger)
    total_earned = Column(BigInteger, default=0)
    boss_damage = Column(BigInteger, default=0)
    work_count = Column(Integer, default=0)
    mine_count = Column(Integer, default=0)
    rank = Column(Integer, nullable=True)
    prize = Column(BigInteger, default=0)
    
    season = relationship("Season", back_populates="leaderboard")

# =============================================================================
# ADMIN ACTION LOG MODEL
# =============================================================================
class AdminActionLog(Base):
    __tablename__ = 'admin_action_logs'
    
    id = Column(Integer, primary_key=True)
    admin_id = Column(BigInteger)
    action_type = Column(String(50))
    target_user_id = Column(BigInteger, nullable=True)
    details = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

# =============================================================================
# GAME SETTINGS MODEL (DYNAMIC CONFIG)
# =============================================================================
class GameSetting(Base):
    __tablename__ = 'game_settings'
    
    id = Column(Integer, primary_key=True)
    setting_key = Column(String(255), unique=True)
    setting_value = Column(Text)
    setting_type = Column(String(20))  # int, float, str, bool, json
    description = Column(Text, nullable=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by = Column(BigInteger, nullable=True)

# =============================================================================
# EVENT MODEL
# =============================================================================
class Event(Base):
    __tablename__ = 'events'
    
    id = Column(Integer, primary_key=True)
    event_type = Column(String(50))  # x2_coins, x2_xp, discount, etc.
    name = Column(String(255))
    description = Column(Text)
    multiplier = Column(Float, default=1.0)
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    is_active = Column(Boolean, default=True)

# =============================================================================
# CREATE DATABASE ENGINE AND SESSION
# =============================================================================
def init_database(database_url="sqlite:///rf_mega_bot.db"):
    engine = create_engine(database_url, echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()

# Export all models
__all__ = [
    'User', 'Inventory', 'Resource', 'Business', 'Pet', 'Rune',
    'Achievement', 'Quest', 'Clan', 'Boss', 'BossDamage',
    'CasinoLog', 'TransactionLog', 'Stock', 'UserStock',
    'Crypto', 'UserCrypto', 'AuctionListing', 'Tournament',
    'TournamentParticipant', 'Season', 'SeasonLeaderboard',
    'AdminActionLog', 'GameSetting', 'Event', 'init_database'
]
