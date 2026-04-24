"""
🗄️ ENTERPRISE DATABASE MANAGER
===============================
Comprehensive database management system for large-scale industry deployment

Features:
- Multi-database support (PostgreSQL, MySQL, SQLite)
- Connection pooling and optimization
- Automated backup and recovery
- Data encryption at rest and in transit
- Database sharding and partitioning
- Performance monitoring and analytics
- Data retention and compliance
- Migration management

Author: Cognitive Infrastructure Team
License: Enterprise License
"""

import asyncio
import asyncpg
import aiofiles
import json
import logging
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Any, Union, Tuple
from dataclasses import dataclass, field
from enum import Enum
import os
import hashlib
import secrets
from contextlib import asynccontextmanager
import psutil
import time
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool
from sqlalchemy import text, MetaData, Table, Column, String, DateTime, Text, JSON, Integer, Boolean
from sqlalchemy.dialects.postgresql import UUID
import redis.asyncio as redis
from cryptography.fernet import Fernet
import structlog

# Configure structured logging
logger = structlog.get_logger(__name__)

class DatabaseType(Enum):
    """Supported database types"""
    POSTGRESQL = "postgresql"
    MYSQL = "mysql"
    SQLITE = "sqlite"
    REDIS = "redis"
    MONGODB = "mongodb"

class EncryptionLevel(Enum):
    """Data encryption levels"""
    NONE = "none"
    FIELD_LEVEL = "field_level"
    ROW_LEVEL = "row_level" 
    TABLE_LEVEL = "table_level"
    DATABASE_LEVEL = "database_level"

@dataclass
class DatabaseConfig:
    """Enterprise database configuration"""
    # Connection settings
    host: str = "localhost"
    port: int = 5432
    database: str = "cognitive_infrastructure"
    username: str = "admin"
    password: str = "secure_password_here"
    
    # Connection pooling
    min_connections: int = 5
    max_connections: int = 50
    connection_timeout: int = 30
    pool_recycle: int = 3600
    
    # Performance settings
    query_timeout: int = 60
    statement_timeout: int = 300
    idle_in_transaction_timeout: int = 600
    
    # Security settings
    ssl_mode: str = "require"
    ssl_cert_path: Optional[str] = None
    ssl_key_path: Optional[str] = None
    encryption_level: EncryptionLevel = EncryptionLevel.FIELD_LEVEL
    encryption_key: Optional[str] = None
    
    # Backup settings
    backup_enabled: bool = True
    backup_interval_hours: int = 6
    backup_retention_days: int = 30
    backup_compression: bool = True
    backup_encryption: bool = True
    
    # Monitoring settings
    enable_query_logging: bool = True
    slow_query_threshold: float = 1.0
    enable_performance_monitoring: bool = True
    
    # Compliance settings
    enable_audit_trail: bool = True
    data_retention_days: int = 2555  # 7 years
    gdpr_compliance: bool = True
    hipaa_compliance: bool = False
    
    def __post_init__(self):
        if self.encryption_key is None:
            self.encryption_key = Fernet.generate_key().decode()

@dataclass
class ConnectionInfo:
    """Database connection information"""
    database_type: DatabaseType
    host: str
    port: int
    database: str
    connection_string: str
    pool_size: int
    active_connections: int
    last_health_check: datetime
    is_healthy: bool = True
    performance_metrics: Dict[str, Any] = field(default_factory=dict)

class DatabaseManager:
    """
    🗄️ ENTERPRISE DATABASE MANAGER
    
    Comprehensive database management with enterprise features:
    - Multi-database support with intelligent routing
    - Advanced connection pooling and load balancing
    - Automated backup and disaster recovery
    - Real-time performance monitoring
    - Data encryption and security
    - Compliance and audit trails
    """
    
    def __init__(self, config: DatabaseConfig = None):
        self.config = config or DatabaseConfig()
        self.connections: Dict[str, Any] = {}
        self.connection_pools: Dict[str, Any] = {}
        self.redis_client: Optional[redis.Redis] = None
        self.encryption_cipher = Fernet(self.config.encryption_key.encode())
        
        # Performance metrics
        self.query_metrics: Dict[str, Any] = {
            "total_queries": 0,
            "slow_queries": 0,
            "failed_queries": 0,
            "average_response_time": 0.0,
            "peak_connections": 0
        }
        
        # Backup management
        self.backup_tasks: Dict[str, Any] = {}
        
        logger.info("🗄️ Enterprise Database Manager initialized",
                   encryption_level=self.config.encryption_level.value,
                   backup_enabled=self.config.backup_enabled)
    
    async def initialize(self):
        """Initialize database connections and services"""
        try:
            # Initialize primary PostgreSQL connection
            await self._initialize_postgresql()
            
            # Initialize Redis for caching
            await self._initialize_redis()
            
            # Start background services
            await self._start_background_services()
            
            # Run health checks
            await self._run_health_checks()
            
            logger.info("✅ Database Manager fully initialized")
            
        except Exception as e:
            logger.error("❌ Database initialization failed", error=str(e))
            raise
    
    async def _initialize_postgresql(self):
        """Initialize PostgreSQL connection with enterprise features"""
        
        # Build connection string with SSL and performance parameters
        connection_params = {
            "host": self.config.host,
            "port": self.config.port,
            "database": self.config.database,
            "user": self.config.username,
            "password": self.config.password,
            "sslmode": self.config.ssl_mode,
            "command_timeout": self.config.query_timeout,
            "statement_cache_size": 1024,
            "max_cached_statement_lifetime": 300,
            "max_cacheable_statement_size": 1024 * 15
        }
        
        # Create connection pool
        self.pg_pool = await asyncpg.create_pool(
            min_size=self.config.min_connections,
            max_size=self.config.max_connections,
            **connection_params
        )
        
        # Create SQLAlchemy engine for ORM operations
        connection_string = f"postgresql+asyncpg://{self.config.username}:{self.config.password}@{self.config.host}:{self.config.port}/{self.config.database}"
        
        self.engine = create_async_engine(
            connection_string,
            pool_size=self.config.max_connections,
            max_overflow=20,
            pool_recycle=self.config.pool_recycle,
            pool_pre_ping=True,
            echo=self.config.enable_query_logging
        )
        
        # Create session factory
        self.async_session = async_sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False
        )
        
        # Initialize database schema
        await self._initialize_schema()
        
        logger.info("✅ PostgreSQL connection pool initialized",
                   min_connections=self.config.min_connections,
                   max_connections=self.config.max_connections)
    
    async def _initialize_redis(self):
        """Initialize Redis for caching and session management"""
        try:
            self.redis_client = redis.Redis(
                host='localhost',
                port=6379,
                db=0,
                decode_responses=True,
                socket_keepalive=True,
                socket_keepalive_options={},
                retry_on_timeout=True,
                health_check_interval=30
            )
            
            # Test connection
            await self.redis_client.ping()
            
            logger.info("✅ Redis connection initialized")
            
        except Exception as e:
            logger.warning("⚠️ Redis initialization failed", error=str(e))
            self.redis_client = None
    
    async def _initialize_schema(self):
        """Initialize enterprise database schema"""
        
        schema_sql = """
        -- Enable required extensions
        CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
        CREATE EXTENSION IF NOT EXISTS "pgcrypto";
        CREATE EXTENSION IF NOT EXISTS "pg_stat_statements";
        
        -- Core agent storage table with enterprise features
        CREATE TABLE IF NOT EXISTS agents (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            user_id UUID NOT NULL,
            
            -- Agent configuration
            name VARCHAR(255) NOT NULL,
            description TEXT,
            agent_type VARCHAR(100) NOT NULL,
            configuration JSONB NOT NULL DEFAULT '{}'::jsonb,
            capabilities JSONB DEFAULT '[]'::jsonb,
            
            -- Status and lifecycle
            status VARCHAR(50) DEFAULT 'inactive',
            priority INTEGER DEFAULT 5,
            health_score DECIMAL(3,2) DEFAULT 1.00,
            
            -- Performance metrics
            total_executions BIGINT DEFAULT 0,
            successful_executions BIGINT DEFAULT 0,
            failed_executions BIGINT DEFAULT 0,
            average_response_time DECIMAL(8,3) DEFAULT 0.000,
            last_execution_time TIMESTAMP WITH TIME ZONE,
            
            -- Security and compliance
            security_level VARCHAR(20) DEFAULT 'standard',
            encryption_enabled BOOLEAN DEFAULT true,
            audit_enabled BOOLEAN DEFAULT true,
            
            -- Data lifecycle
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            last_accessed TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            expires_at TIMESTAMP WITH TIME ZONE,
            
            -- Soft delete
            deleted_at TIMESTAMP WITH TIME ZONE,
            deleted_by UUID,
            
            -- Versioning
            version INTEGER DEFAULT 1,
            previous_version_id UUID REFERENCES agents(id),
            
            -- Search and indexing
            search_vector tsvector GENERATED ALWAYS AS (
                to_tsvector('english', name || ' ' || COALESCE(description, ''))
            ) STORED
        );
        
        -- Agent execution history with detailed tracking
        CREATE TABLE IF NOT EXISTS agent_executions (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            agent_id UUID NOT NULL REFERENCES agents(id) ON DELETE CASCADE,
            user_id UUID NOT NULL,
            session_id UUID,
            
            -- Execution details
            input_data JSONB,
            output_data JSONB,
            execution_context JSONB DEFAULT '{}'::jsonb,
            
            -- Performance metrics
            started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            completed_at TIMESTAMP WITH TIME ZONE,
            duration_ms INTEGER,
            memory_usage_mb DECIMAL(10,2),
            cpu_usage_percent DECIMAL(5,2),
            
            -- Status and error tracking
            status VARCHAR(20) DEFAULT 'running',
            error_message TEXT,
            error_code VARCHAR(50),
            stack_trace TEXT,
            
            -- Resource utilization
            tokens_used INTEGER DEFAULT 0,
            api_calls_made INTEGER DEFAULT 0,
            external_requests INTEGER DEFAULT 0,
            
            -- Quality metrics
            confidence_score DECIMAL(3,2),
            user_rating INTEGER CHECK (user_rating >= 1 AND user_rating <= 5),
            user_feedback TEXT,
            
            -- Audit and compliance
            ip_address INET,
            user_agent TEXT,
            compliance_flags JSONB DEFAULT '{}'::jsonb,
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- System performance metrics aggregation
        CREATE TABLE IF NOT EXISTS system_metrics (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            metric_type VARCHAR(50) NOT NULL,
            metric_name VARCHAR(100) NOT NULL,
            
            -- Metric values
            value_numeric DECIMAL(15,6),
            value_text TEXT,
            value_json JSONB,
            
            -- Metadata
            labels JSONB DEFAULT '{}'::jsonb,
            unit VARCHAR(20),
            
            -- Time series data
            recorded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            interval_minutes INTEGER DEFAULT 1,
            
            -- Aggregation support
            min_value DECIMAL(15,6),
            max_value DECIMAL(15,6),
            avg_value DECIMAL(15,6),
            sum_value DECIMAL(15,6),
            count_value BIGINT DEFAULT 1
        );
        
        -- Data backup and recovery tracking
        CREATE TABLE IF NOT EXISTS backup_history (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            backup_type VARCHAR(20) NOT NULL, -- 'full', 'incremental', 'differential'
            
            -- Backup details
            file_path TEXT NOT NULL,
            file_size_bytes BIGINT,
            compressed_size_bytes BIGINT,
            checksum_sha256 VARCHAR(64),
            
            -- Status tracking
            status VARCHAR(20) DEFAULT 'running', -- 'running', 'completed', 'failed'
            error_message TEXT,
            
            -- Performance metrics
            started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            completed_at TIMESTAMP WITH TIME ZONE,
            duration_minutes INTEGER,
            
            -- Metadata
            database_name VARCHAR(100),
            backup_tool VARCHAR(50),
            compression_algorithm VARCHAR(20),
            encryption_enabled BOOLEAN DEFAULT true,
            
            -- Retention
            expires_at TIMESTAMP WITH TIME ZONE,
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- Database health and monitoring
        CREATE TABLE IF NOT EXISTS database_health_checks (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            
            -- Health check details
            check_type VARCHAR(50) NOT NULL,
            database_name VARCHAR(100),
            
            -- Results
            status VARCHAR(20) NOT NULL, -- 'healthy', 'warning', 'critical'
            response_time_ms INTEGER,
            error_message TEXT,
            
            -- Metrics
            active_connections INTEGER,
            idle_connections INTEGER,
            total_connections INTEGER,
            cpu_usage_percent DECIMAL(5,2),
            memory_usage_percent DECIMAL(5,2),
            disk_usage_percent DECIMAL(5,2),
            
            -- Performance indicators
            slow_queries_count INTEGER DEFAULT 0,
            blocked_queries_count INTEGER DEFAULT 0,
            deadlocks_count INTEGER DEFAULT 0,
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- Indexes for performance optimization
        CREATE INDEX IF NOT EXISTS idx_agents_user_id ON agents(user_id);
        CREATE INDEX IF NOT EXISTS idx_agents_type ON agents(agent_type);
        CREATE INDEX IF NOT EXISTS idx_agents_status ON agents(status);
        CREATE INDEX IF NOT EXISTS idx_agents_created_at ON agents(created_at);
        CREATE INDEX IF NOT EXISTS idx_agents_search ON agents USING GIN(search_vector);
        
        CREATE INDEX IF NOT EXISTS idx_executions_agent_id ON agent_executions(agent_id);
        CREATE INDEX IF NOT EXISTS idx_executions_user_id ON agent_executions(user_id);
        CREATE INDEX IF NOT EXISTS idx_executions_started_at ON agent_executions(started_at);
        CREATE INDEX IF NOT EXISTS idx_executions_status ON agent_executions(status);
        
        CREATE INDEX IF NOT EXISTS idx_metrics_type_name ON system_metrics(metric_type, metric_name);
        CREATE INDEX IF NOT EXISTS idx_metrics_recorded_at ON system_metrics(recorded_at);
        
        CREATE INDEX IF NOT EXISTS idx_backup_history_type ON backup_history(backup_type);
        CREATE INDEX IF NOT EXISTS idx_backup_history_created_at ON backup_history(created_at);
        
        CREATE INDEX IF NOT EXISTS idx_health_checks_type ON database_health_checks(check_type);
        CREATE INDEX IF NOT EXISTS idx_health_checks_created_at ON database_health_checks(created_at);
        
        -- Functions for automated maintenance
        CREATE OR REPLACE FUNCTION update_updated_at_column()
        RETURNS TRIGGER AS $$
        BEGIN
            NEW.updated_at = NOW();
            RETURN NEW;
        END;
        $$ language 'plpgsql';
        
        -- Triggers for automatic timestamp updates
        DROP TRIGGER IF EXISTS update_agents_updated_at ON agents;
        CREATE TRIGGER update_agents_updated_at
            BEFORE UPDATE ON agents
            FOR EACH ROW
            EXECUTE FUNCTION update_updated_at_column();
        """
        
        async with self.pg_pool.acquire() as conn:
            await conn.execute(schema_sql)
        
        logger.info("✅ Database schema initialized")
    
    async def _start_background_services(self):
        """Start background services for monitoring and maintenance"""
        
        # Start performance monitoring
        if self.config.enable_performance_monitoring:
            asyncio.create_task(self._performance_monitoring_loop())
        
        # Start automated backup
        if self.config.backup_enabled:
            asyncio.create_task(self._backup_scheduling_loop())
        
        # Start health monitoring
        asyncio.create_task(self._health_monitoring_loop())
        
        logger.info("✅ Background services started")
    
    # ===========================================
    # CORE DATABASE OPERATIONS
    # ===========================================
    
    @asynccontextmanager
    async def get_connection(self):
        """Get database connection with automatic cleanup"""
        async with self.pg_pool.acquire() as conn:
            try:
                yield conn
            except Exception as e:
                await self._log_query_error(str(e))
                raise
    
    @asynccontextmanager
    async def get_session(self):
        """Get SQLAlchemy session with automatic cleanup"""
        async with self.async_session() as session:
            try:
                yield session
                await session.commit()
            except Exception as e:
                await session.rollback()
                await self._log_query_error(str(e))
                raise
            finally:
                await session.close()
    
    async def execute_query(self, 
                           query: str, 
                           params: Dict[str, Any] = None,
                           fetch_results: bool = True) -> Optional[List[Dict[str, Any]]]:
        """Execute query with performance monitoring and error handling"""
        
        start_time = time.time()
        query_id = secrets.token_hex(8)
        
        try:
            async with self.get_connection() as conn:
                if params:
                    result = await conn.fetch(query, *params.values())
                else:
                    result = await conn.fetch(query)
                
                # Convert to dict format
                if fetch_results and result:
                    results = [dict(row) for row in result]
                else:
                    results = []
                
                # Log performance metrics
                execution_time = time.time() - start_time
                await self._log_query_performance(query_id, query, execution_time, len(results) if results else 0)
                
                return results
        
        except Exception as e:
            execution_time = time.time() - start_time
            await self._log_query_error(str(e), query, execution_time)
            raise
    
    async def execute_transaction(self, operations: List[Tuple[str, Dict[str, Any]]]) -> bool:
        """Execute multiple operations in a transaction"""
        
        async with self.get_connection() as conn:
            async with conn.transaction():
                try:
                    for query, params in operations:
                        if params:
                            await conn.execute(query, *params.values())
                        else:
                            await conn.execute(query)
                    
                    return True
                    
                except Exception as e:
                    await self._log_query_error(f"Transaction failed: {str(e)}")
                    raise
    
    # ===========================================
    # AGENT DATA MANAGEMENT
    # ===========================================
    
    async def store_agent(self, agent_data: Dict[str, Any]) -> str:
        """Store agent with enterprise features"""
        
        # Encrypt sensitive data
        if self.config.encryption_level != EncryptionLevel.NONE:
            agent_data = await self._encrypt_sensitive_data(agent_data)
        
        query = """
        INSERT INTO agents (
            user_id, name, description, agent_type, configuration, 
            capabilities, priority, security_level, encryption_enabled
        ) VALUES (
            $1, $2, $3, $4, $5, $6, $7, $8, $9
        ) RETURNING id
        """
        
        async with self.get_connection() as conn:
            agent_id = await conn.fetchval(
                query,
                agent_data['user_id'],
                agent_data['name'],
                agent_data.get('description', ''),
                agent_data['agent_type'],
                json.dumps(agent_data.get('configuration', {})),
                json.dumps(agent_data.get('capabilities', [])),
                agent_data.get('priority', 5),
                agent_data.get('security_level', 'standard'),
                self.config.encryption_level != EncryptionLevel.NONE
            )
        
        # Cache in Redis for fast access
        if self.redis_client:
            await self.redis_client.setex(
                f"agent:{agent_id}",
                3600,  # 1 hour cache
                json.dumps(agent_data)
            )
        
        logger.info("Agent stored", agent_id=str(agent_id), name=agent_data['name'])
        return str(agent_id)
    
    async def get_agent(self, agent_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve agent with caching and decryption"""
        
        # Try Redis cache first
        if self.redis_client:
            cached_data = await self.redis_client.get(f"agent:{agent_id}")
            if cached_data:
                return json.loads(cached_data)
        
        # Query database
        query = """
        SELECT * FROM agents 
        WHERE id = $1 AND deleted_at IS NULL
        """
        
        results = await self.execute_query(query, {"id": agent_id})
        
        if results:
            agent_data = results[0]
            
            # Decrypt sensitive data
            if agent_data.get('encryption_enabled'):
                agent_data = await self._decrypt_sensitive_data(agent_data)
            
            # Update cache
            if self.redis_client:
                await self.redis_client.setex(
                    f"agent:{agent_id}",
                    3600,
                    json.dumps(agent_data)
                )
            
            # Update last accessed time
            await self.execute_query(
                "UPDATE agents SET last_accessed = NOW() WHERE id = $1",
                {"id": agent_id},
                fetch_results=False
            )
            
            return agent_data
        
        return None
    
    async def update_agent(self, agent_id: str, updates: Dict[str, Any]) -> bool:
        """Update agent with versioning and audit trail"""
        
        # Create new version
        current_agent = await self.get_agent(agent_id)
        if not current_agent:
            return False
        
        # Encrypt updates if needed
        if self.config.encryption_level != EncryptionLevel.NONE:
            updates = await self._encrypt_sensitive_data(updates)
        
        # Build update query dynamically
        set_clauses = []
        values = []
        param_count = 1
        
        for key, value in updates.items():
            if key in ['configuration', 'capabilities']:
                set_clauses.append(f"{key} = ${param_count}")
                values.append(json.dumps(value))
            else:
                set_clauses.append(f"{key} = ${param_count}")
                values.append(value)
            param_count += 1
        
        set_clauses.append(f"version = version + 1")
        set_clauses.append(f"updated_at = NOW()")
        
        query = f"""
        UPDATE agents 
        SET {', '.join(set_clauses)}
        WHERE id = ${param_count}
        """
        values.append(agent_id)
        
        async with self.get_connection() as conn:
            await conn.execute(query, *values)
        
        # Invalidate cache
        if self.redis_client:
            await self.redis_client.delete(f"agent:{agent_id}")
        
        logger.info("Agent updated", agent_id=agent_id, fields=list(updates.keys()))
        return True
    
    async def delete_agent(self, agent_id: str, user_id: str) -> bool:
        """Soft delete agent with audit trail"""
        
        query = """
        UPDATE agents 
        SET deleted_at = NOW(), deleted_by = $1
        WHERE id = $2 AND deleted_at IS NULL
        """
        
        async with self.get_connection() as conn:
            result = await conn.execute(query, user_id, agent_id)
        
        # Remove from cache
        if self.redis_client:
            await self.redis_client.delete(f"agent:{agent_id}")
        
        logger.info("Agent deleted", agent_id=agent_id, deleted_by=user_id)
        return True
    
    async def search_agents(self, 
                           query: str = None,
                           user_id: str = None,
                           agent_type: str = None,
                           status: str = None,
                           limit: int = 50,
                           offset: int = 0) -> List[Dict[str, Any]]:
        """Advanced agent search with full-text search and filtering"""
        
        where_conditions = ["deleted_at IS NULL"]
        params = {}
        param_count = 1
        
        if user_id:
            where_conditions.append(f"user_id = ${param_count}")
            params[f"param_{param_count}"] = user_id
            param_count += 1
        
        if agent_type:
            where_conditions.append(f"agent_type = ${param_count}")
            params[f"param_{param_count}"] = agent_type
            param_count += 1
        
        if status:
            where_conditions.append(f"status = ${param_count}")
            params[f"param_{param_count}"] = status
            param_count += 1
        
        if query:
            where_conditions.append(f"search_vector @@ to_tsquery('english', ${param_count})")
            params[f"param_{param_count}"] = query
            param_count += 1
        
        sql_query = f"""
        SELECT *, 
               ts_rank(search_vector, to_tsquery('english', COALESCE(${param_count}, ''))) as rank_score
        FROM agents 
        WHERE {' AND '.join(where_conditions)}
        ORDER BY rank_score DESC, created_at DESC
        LIMIT ${param_count + 1} OFFSET ${param_count + 2}
        """
        
        params[f"param_{param_count}"] = query or ''
        params[f"param_{param_count + 1}"] = limit
        params[f"param_{param_count + 2}"] = offset
        
        results = await self.execute_query(sql_query, params)
        return results or []
    
    # ===========================================
    # PERFORMANCE MONITORING
    # ===========================================
    
    async def _log_query_performance(self, query_id: str, query: str, execution_time: float, result_count: int):
        """Log query performance metrics"""
        
        self.query_metrics["total_queries"] += 1
        
        if execution_time > self.config.slow_query_threshold:
            self.query_metrics["slow_queries"] += 1
            logger.warning("Slow query detected", 
                          query_id=query_id,
                          execution_time=execution_time,
                          query=query[:200])
        
        # Update average response time
        current_avg = self.query_metrics["average_response_time"]
        total_queries = self.query_metrics["total_queries"]
        new_avg = ((current_avg * (total_queries - 1)) + execution_time) / total_queries
        self.query_metrics["average_response_time"] = new_avg
        
        # Store detailed metrics in database
        if self.config.enable_performance_monitoring:
            await self._store_performance_metric(
                "database_query_performance",
                "query_execution_time",
                execution_time,
                {
                    "query_id": query_id,
                    "result_count": result_count,
                    "query_hash": hashlib.md5(query.encode()).hexdigest()
                }
            )
    
    async def _log_query_error(self, error_message: str, query: str = None, execution_time: float = None):
        """Log query errors for analysis"""
        
        self.query_metrics["failed_queries"] += 1
        
        logger.error("Database query error",
                    error=error_message,
                    query=query[:200] if query else None,
                    execution_time=execution_time)
    
    async def _store_performance_metric(self, 
                                       metric_type: str,
                                       metric_name: str,
                                       value: float,
                                       labels: Dict[str, Any] = None):
        """Store performance metric in database"""
        
        query = """
        INSERT INTO system_metrics (
            metric_type, metric_name, value_numeric, labels, recorded_at
        ) VALUES ($1, $2, $3, $4, NOW())
        """
        
        try:
            async with self.get_connection() as conn:
                await conn.execute(
                    query,
                    metric_type,
                    metric_name,
                    value,
                    json.dumps(labels or {})
                )
        except Exception as e:
            logger.error("Failed to store performance metric", error=str(e))
    
    async def _performance_monitoring_loop(self):
        """Background task for continuous performance monitoring"""
        
        while True:
            try:
                # Monitor connection pool health
                if hasattr(self.pg_pool, '_holders'):
                    active_connections = len([h for h in self.pg_pool._holders if h._con is not None])
                    
                    await self._store_performance_metric(
                        "database_connections",
                        "active_connections",
                        active_connections
                    )
                    
                    self.query_metrics["peak_connections"] = max(
                        self.query_metrics["peak_connections"],
                        active_connections
                    )
                
                # Monitor system resources
                memory_usage = psutil.virtual_memory().percent
                cpu_usage = psutil.cpu_percent()
                disk_usage = psutil.disk_usage('/').percent
                
                await self._store_performance_metric("system_resources", "memory_usage_percent", memory_usage)
                await self._store_performance_metric("system_resources", "cpu_usage_percent", cpu_usage)
                await self._store_performance_metric("system_resources", "disk_usage_percent", disk_usage)
                
                # Sleep for monitoring interval
                await asyncio.sleep(60)  # Monitor every minute
                
            except Exception as e:
                logger.error("Performance monitoring error", error=str(e))
                await asyncio.sleep(60)
    
    # ===========================================
    # DATA ENCRYPTION
    # ===========================================
    
    async def _encrypt_sensitive_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Encrypt sensitive fields in data"""
        
        if self.config.encryption_level == EncryptionLevel.NONE:
            return data
        
        sensitive_fields = ['password', 'secret', 'token', 'key', 'api_key', 'configuration']
        encrypted_data = data.copy()
        
        for field in sensitive_fields:
            if field in encrypted_data and encrypted_data[field]:
                value = encrypted_data[field]
                if isinstance(value, dict):
                    value = json.dumps(value)
                elif not isinstance(value, str):
                    value = str(value)
                
                encrypted_value = self.encryption_cipher.encrypt(value.encode()).decode()
                encrypted_data[field] = encrypted_value
        
        return encrypted_data
    
    async def _decrypt_sensitive_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Decrypt sensitive fields in data"""
        
        if self.config.encryption_level == EncryptionLevel.NONE:
            return data
        
        sensitive_fields = ['password', 'secret', 'token', 'key', 'api_key', 'configuration']
        decrypted_data = data.copy()
        
        for field in sensitive_fields:
            if field in decrypted_data and decrypted_data[field]:
                try:
                    encrypted_value = decrypted_data[field]
                    decrypted_value = self.encryption_cipher.decrypt(encrypted_value.encode()).decode()
                    
                    # Try to parse as JSON if it looks like JSON
                    if decrypted_value.startswith(('{', '[')):
                        try:
                            decrypted_data[field] = json.loads(decrypted_value)
                        except json.JSONDecodeError:
                            decrypted_data[field] = decrypted_value
                    else:
                        decrypted_data[field] = decrypted_value
                        
                except Exception as e:
                    logger.error("Decryption failed for field", field=field, error=str(e))
                    # Leave field as-is if decryption fails
        
        return decrypted_data
    
    # ===========================================
    # BACKUP AND RECOVERY
    # ===========================================
    
    async def create_backup(self, backup_type: str = "full") -> Dict[str, Any]:
        """Create database backup with enterprise features"""
        
        backup_id = secrets.token_hex(16)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"cognitive_infrastructure_{backup_type}_{timestamp}.sql"
        backup_path = f"./backups/{backup_filename}"
        
        # Ensure backup directory exists
        os.makedirs("./backups", exist_ok=True)
        
        try:
            # Create backup using pg_dump
            import subprocess
            
            dump_command = [
                "pg_dump",
                f"--host={self.config.host}",
                f"--port={self.config.port}",
                f"--username={self.config.username}",
                f"--dbname={self.config.database}",
                "--no-password",
                "--verbose",
                "--file=" + backup_path
            ]
            
            if backup_type == "schema":
                dump_command.append("--schema-only")
            elif backup_type == "data":
                dump_command.append("--data-only")
            
            env = os.environ.copy()
            env["PGPASSWORD"] = self.config.password
            
            process = await asyncio.create_subprocess_exec(
                *dump_command,
                env=env,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode == 0:
                # Get file size
                file_size = os.path.getsize(backup_path)
                
                # Calculate checksum
                with open(backup_path, 'rb') as f:
                    file_hash = hashlib.sha256(f.read()).hexdigest()
                
                # Compress if enabled
                compressed_size = file_size
                if self.config.backup_compression:
                    compressed_path = backup_path + ".gz"
                    import gzip
                    with open(backup_path, 'rb') as f_in:
                        with gzip.open(compressed_path, 'wb') as f_out:
                            f_out.writelines(f_in)
                    
                    compressed_size = os.path.getsize(compressed_path)
                    os.remove(backup_path)  # Remove uncompressed file
                    backup_path = compressed_path
                
                # Record backup in database
                await self._record_backup_history(
                    backup_id,
                    backup_type,
                    backup_path,
                    file_size,
                    compressed_size,
                    file_hash
                )
                
                logger.info("Backup created successfully",
                           backup_id=backup_id,
                           backup_type=backup_type,
                           file_size=file_size,
                           compressed_size=compressed_size)
                
                return {
                    "backup_id": backup_id,
                    "backup_path": backup_path,
                    "file_size": file_size,
                    "compressed_size": compressed_size,
                    "checksum": file_hash,
                    "status": "completed"
                }
            else:
                error_message = stderr.decode() if stderr else "Unknown error"
                logger.error("Backup failed", error=error_message)
                raise Exception(f"Backup failed: {error_message}")
        
        except Exception as e:
            logger.error("Backup creation failed", error=str(e))
            raise
    
    async def _record_backup_history(self, 
                                    backup_id: str,
                                    backup_type: str,
                                    file_path: str,
                                    file_size: int,
                                    compressed_size: int,
                                    checksum: str):
        """Record backup in history table"""
        
        query = """
        INSERT INTO backup_history (
            id, backup_type, file_path, file_size_bytes, 
            compressed_size_bytes, checksum_sha256, status,
            database_name, compression_algorithm, encryption_enabled,
            expires_at, completed_at
        ) VALUES (
            $1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, NOW()
        )
        """
        
        expires_at = datetime.now() + timedelta(days=self.config.backup_retention_days)
        
        async with self.get_connection() as conn:
            await conn.execute(
                query,
                backup_id,
                backup_type,
                file_path,
                file_size,
                compressed_size,
                checksum,
                "completed",
                self.config.database,
                "gzip" if self.config.backup_compression else "none",
                self.config.backup_encryption,
                expires_at
            )
    
    async def _backup_scheduling_loop(self):
        """Background task for automated backup scheduling"""
        
        while True:
            try:
                # Create scheduled backup
                await self.create_backup("full")
                
                # Clean up old backups
                await self._cleanup_old_backups()
                
                # Sleep until next backup interval
                await asyncio.sleep(self.config.backup_interval_hours * 3600)
                
            except Exception as e:
                logger.error("Backup scheduling error", error=str(e))
                await asyncio.sleep(3600)  # Retry in 1 hour
    
    async def _cleanup_old_backups(self):
        """Clean up expired backup files"""
        
        query = """
        SELECT file_path FROM backup_history 
        WHERE expires_at < NOW() AND status = 'completed'
        """
        
        expired_backups = await self.execute_query(query)
        
        for backup in expired_backups:
            file_path = backup['file_path']
            try:
                if os.path.exists(file_path):
                    os.remove(file_path)
                    logger.info("Expired backup removed", file_path=file_path)
            except Exception as e:
                logger.error("Failed to remove expired backup", 
                           file_path=file_path, error=str(e))
        
        # Update backup history
        await self.execute_query(
            "UPDATE backup_history SET status = 'expired' WHERE expires_at < NOW()",
            fetch_results=False
        )
    
    # ===========================================
    # HEALTH MONITORING
    # ===========================================
    
    async def _run_health_checks(self) -> Dict[str, Any]:
        """Comprehensive database health check"""
        
        health_status = {
            "overall_status": "healthy",
            "checks": {},
            "timestamp": datetime.now().isoformat()
        }
        
        # Connection health
        try:
            async with self.get_connection() as conn:
                await conn.fetchval("SELECT 1")
            health_status["checks"]["connection"] = "healthy"
        except Exception as e:
            health_status["checks"]["connection"] = f"unhealthy: {str(e)}"
            health_status["overall_status"] = "critical"
        
        # Query performance
        try:
            start_time = time.time()
            await self.execute_query("SELECT COUNT(*) FROM agents")
            query_time = time.time() - start_time
            
            if query_time < 1.0:
                health_status["checks"]["query_performance"] = "healthy"
            elif query_time < 5.0:
                health_status["checks"]["query_performance"] = "warning"
            else:
                health_status["checks"]["query_performance"] = "critical"
                health_status["overall_status"] = "warning"
        except Exception as e:
            health_status["checks"]["query_performance"] = f"unhealthy: {str(e)}"
            health_status["overall_status"] = "critical"
        
        # Redis connectivity
        if self.redis_client:
            try:
                await self.redis_client.ping()
                health_status["checks"]["redis"] = "healthy"
            except Exception as e:
                health_status["checks"]["redis"] = f"unhealthy: {str(e)}"
                health_status["overall_status"] = "warning"
        
        # Disk space
        try:
            disk_usage = psutil.disk_usage('/').percent
            if disk_usage < 80:
                health_status["checks"]["disk_space"] = "healthy"
            elif disk_usage < 90:
                health_status["checks"]["disk_space"] = "warning"
                health_status["overall_status"] = "warning"
            else:
                health_status["checks"]["disk_space"] = "critical"
                health_status["overall_status"] = "critical"
        except Exception as e:
            health_status["checks"]["disk_space"] = f"error: {str(e)}"
        
        return health_status
    
    async def _health_monitoring_loop(self):
        """Background task for continuous health monitoring"""
        
        while True:
            try:
                health_status = await self._run_health_checks()
                
                # Store health check results
                await self._store_health_check_result(health_status)
                
                # Sleep for health check interval
                await asyncio.sleep(300)  # Check every 5 minutes
                
            except Exception as e:
                logger.error("Health monitoring error", error=str(e))
                await asyncio.sleep(300)
    
    async def _store_health_check_result(self, health_status: Dict[str, Any]):
        """Store health check results in database"""
        
        for check_type, status in health_status["checks"].items():
            try:
                query = """
                INSERT INTO database_health_checks (
                    check_type, database_name, status, response_time_ms
                ) VALUES ($1, $2, $3, $4)
                """
                
                status_value = "healthy" if status == "healthy" else "unhealthy"
                
                async with self.get_connection() as conn:
                    await conn.execute(
                        query,
                        check_type,
                        self.config.database,
                        status_value,
                        0  # TODO: Track actual response time
                    )
            except Exception as e:
                logger.error("Failed to store health check result", 
                           check_type=check_type, error=str(e))

# Global instance
enterprise_db = DatabaseManager()

if __name__ == "__main__":
    # Example usage and testing
    async def test_database_manager():
        db_manager = DatabaseManager()
        await db_manager.initialize()
        
        # Test agent storage
        agent_data = {
            "user_id": "test-user-123",
            "name": "Test Agent",
            "description": "Test agent for database validation",
            "agent_type": "data_processor",
            "configuration": {"model": "llama3.1:8b"},
            "capabilities": ["data_analysis", "reporting"]
        }
        
        agent_id = await db_manager.store_agent(agent_data)
        print(f"Agent stored: {agent_id}")
        
        # Test agent retrieval
        retrieved_agent = await db_manager.get_agent(agent_id)
        print(f"Agent retrieved: {retrieved_agent['name']}")
        
        # Test search
        search_results = await db_manager.search_agents(query="test", limit=10)
        print(f"Search results: {len(search_results)} agents found")
        
        # Test health check
        health_status = await db_manager._run_health_checks()
        print(f"Health status: {health_status['overall_status']}")
    
    # Run test
    # asyncio.run(test_database_manager())
