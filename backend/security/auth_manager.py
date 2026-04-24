"""
🔐 ENTERPRISE AUTHENTICATION & AUTHORIZATION MANAGER
===================================================
Comprehensive security system for large-scale industry deployment

Features:
- Multi-factor authentication (MFA)
- JWT token management with refresh tokens
- Role-based access control (RBAC)
- OAuth 2.0 integration
- Session management
- Audit logging
- Rate limiting & brute force protection

Author: Cognitive Infrastructure Team
License: Enterprise License
"""

import asyncio
import hashlib
import secrets
import jwt
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple, Any
from functools import wraps
import redis
from passlib.context import CryptContext
from fastapi import HTTPException, Security, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials, OAuth2PasswordBearer
import pyotp
import qrcode
from io import BytesIO
import base64
import logging
from dataclasses import dataclass
from enum import Enum
import asyncpg
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
import structlog

# Configure structured logging
logger = structlog.get_logger(__name__)

class UserRole(Enum):
    """Enterprise user roles with hierarchical permissions"""
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    MANAGER = "manager"
    DEVELOPER = "developer"
    ANALYST = "analyst"
    USER = "user"
    READONLY = "readonly"
    GUEST = "guest"

class PermissionLevel(Enum):
    """Permission levels for resource access"""
    CREATE = "create"
    READ = "read" 
    UPDATE = "update"
    DELETE = "delete"
    EXECUTE = "execute"
    ADMIN = "admin"

@dataclass
class SecurityConfig:
    """Enterprise security configuration"""
    # JWT Configuration
    SECRET_KEY: str = secrets.token_urlsafe(32)
    ALGORITHM: str = "RS256"  # RSA for enterprise
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30
    
    # Password Security
    PASSWORD_MIN_LENGTH: int = 12
    PASSWORD_REQUIRE_UPPERCASE: bool = True
    PASSWORD_REQUIRE_LOWERCASE: bool = True
    PASSWORD_REQUIRE_NUMBERS: bool = True
    PASSWORD_REQUIRE_SPECIAL: bool = True
    PASSWORD_HISTORY_COUNT: int = 10
    
    # MFA Configuration
    MFA_REQUIRED: bool = True
    MFA_ISSUER: str = "Cognitive Infrastructure"
    
    # Rate Limiting
    MAX_LOGIN_ATTEMPTS: int = 5
    LOCKOUT_DURATION_MINUTES: int = 30
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_WINDOW_MINUTES: int = 15
    
    # Session Security
    SESSION_TIMEOUT_MINUTES: int = 480  # 8 hours
    CONCURRENT_SESSIONS_MAX: int = 3
    
    # Audit Configuration
    AUDIT_LOG_RETENTION_DAYS: int = 365
    SENSITIVE_FIELDS: List[str] = None
    
    def __post_init__(self):
        if self.SENSITIVE_FIELDS is None:
            self.SENSITIVE_FIELDS = ["password", "secret", "token", "key", "auth"]

class EnterpriseAuthManager:
    """
    🔐 ENTERPRISE AUTHENTICATION MANAGER
    
    Comprehensive security system with enterprise-grade features:
    - Multi-factor authentication
    - Advanced session management
    - Role-based access control
    - Audit logging
    - Intrusion detection
    """
    
    def __init__(self, config: SecurityConfig = None):
        self.config = config or SecurityConfig()
        self.pwd_context = CryptContext(
            schemes=["argon2", "bcrypt"], 
            deprecated="auto",
            argon2__memory_cost=102400,  # Enterprise-grade hashing
            argon2__time_cost=2,
            argon2__parallelism=8
        )
        
        # Initialize Redis for session management
        self.redis_client = redis.Redis(
            host='localhost',
            port=6379,
            db=1,  # Separate DB for auth
            decode_responses=True
        )
        
        # Initialize security components
        self.oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")
        self.security_bearer = HTTPBearer(auto_error=False)
        
        logger.info("🔐 Enterprise Auth Manager initialized", 
                   security_level="enterprise",
                   mfa_enabled=self.config.MFA_REQUIRED)
    
    async def initialize_database(self, db_url: str):
        """Initialize enterprise security database schema"""
        self.engine = create_async_engine(db_url, echo=False)
        self.AsyncSessionLocal = sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )
        
        # Create security tables
        await self._create_security_tables()
        logger.info("🗄️ Security database initialized")
    
    async def _create_security_tables(self):
        """Create enterprise security database schema"""
        create_tables_sql = """
        -- Users table with enterprise features
        CREATE TABLE IF NOT EXISTS users (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            email VARCHAR(255) UNIQUE NOT NULL,
            username VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            password_history JSONB DEFAULT '[]'::jsonb,
            
            -- Profile information
            first_name VARCHAR(100),
            last_name VARCHAR(100),
            department VARCHAR(100),
            title VARCHAR(100),
            
            -- Security settings
            role VARCHAR(20) NOT NULL DEFAULT 'user',
            permissions JSONB DEFAULT '{}'::jsonb,
            mfa_enabled BOOLEAN DEFAULT false,
            mfa_secret VARCHAR(32),
            backup_codes JSONB DEFAULT '[]'::jsonb,
            
            -- Account status
            is_active BOOLEAN DEFAULT true,
            is_verified BOOLEAN DEFAULT false,
            last_login TIMESTAMP WITH TIME ZONE,
            failed_login_attempts INTEGER DEFAULT 0,
            locked_until TIMESTAMP WITH TIME ZONE,
            
            -- Audit fields
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            created_by UUID REFERENCES users(id),
            
            -- Compliance
            gdpr_consent BOOLEAN DEFAULT false,
            gdpr_consent_date TIMESTAMP WITH TIME ZONE,
            data_retention_until TIMESTAMP WITH TIME ZONE
        );
        
        -- Sessions table for enterprise session management
        CREATE TABLE IF NOT EXISTS user_sessions (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            session_token VARCHAR(255) UNIQUE NOT NULL,
            refresh_token VARCHAR(255) UNIQUE NOT NULL,
            
            -- Session metadata
            ip_address INET,
            user_agent TEXT,
            device_fingerprint VARCHAR(255),
            location JSONB,
            
            -- Session control
            expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
            last_accessed TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            is_active BOOLEAN DEFAULT true,
            
            -- Security flags
            is_suspicious BOOLEAN DEFAULT false,
            risk_score INTEGER DEFAULT 0,
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- Audit log for security events
        CREATE TABLE IF NOT EXISTS security_audit_log (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            user_id UUID REFERENCES users(id),
            session_id UUID REFERENCES user_sessions(id),
            
            -- Event details
            event_type VARCHAR(50) NOT NULL,
            event_category VARCHAR(30) NOT NULL,
            severity VARCHAR(20) NOT NULL,
            description TEXT,
            
            -- Context information
            ip_address INET,
            user_agent TEXT,
            resource_accessed VARCHAR(255),
            action_performed VARCHAR(100),
            
            -- Security analysis
            risk_score INTEGER DEFAULT 0,
            threat_indicators JSONB DEFAULT '{}'::jsonb,
            
            -- Compliance
            retention_class VARCHAR(20) DEFAULT 'standard',
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- Permission groups for RBAC
        CREATE TABLE IF NOT EXISTS permission_groups (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            name VARCHAR(100) UNIQUE NOT NULL,
            description TEXT,
            permissions JSONB NOT NULL DEFAULT '{}'::jsonb,
            
            -- Hierarchy
            parent_group_id UUID REFERENCES permission_groups(id),
            level INTEGER DEFAULT 0,
            
            -- Metadata
            is_system_group BOOLEAN DEFAULT false,
            is_active BOOLEAN DEFAULT true,
            
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- User group memberships
        CREATE TABLE IF NOT EXISTS user_group_memberships (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            group_id UUID NOT NULL REFERENCES permission_groups(id) ON DELETE CASCADE,
            
            -- Membership details
            granted_by UUID REFERENCES users(id),
            granted_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
            expires_at TIMESTAMP WITH TIME ZONE,
            is_active BOOLEAN DEFAULT true,
            
            UNIQUE(user_id, group_id)
        );
        
        -- API keys for service authentication
        CREATE TABLE IF NOT EXISTS api_keys (
            id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
            user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            
            -- Key details
            key_name VARCHAR(100) NOT NULL,
            key_hash VARCHAR(255) UNIQUE NOT NULL,
            key_prefix VARCHAR(20) NOT NULL,
            
            -- Permissions and scope
            scopes JSONB DEFAULT '[]'::jsonb,
            rate_limit INTEGER DEFAULT 1000,
            allowed_ips JSONB DEFAULT '[]'::jsonb,
            
            -- Status
            is_active BOOLEAN DEFAULT true,
            last_used TIMESTAMP WITH TIME ZONE,
            usage_count INTEGER DEFAULT 0,
            
            -- Lifecycle
            expires_at TIMESTAMP WITH TIME ZONE,
            created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
        );
        
        -- Indexes for performance
        CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
        CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
        CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
        CREATE INDEX IF NOT EXISTS idx_sessions_user_id ON user_sessions(user_id);
        CREATE INDEX IF NOT EXISTS idx_sessions_token ON user_sessions(session_token);
        CREATE INDEX IF NOT EXISTS idx_audit_user_id ON security_audit_log(user_id);
        CREATE INDEX IF NOT EXISTS idx_audit_event_type ON security_audit_log(event_type);
        CREATE INDEX IF NOT EXISTS idx_audit_created_at ON security_audit_log(created_at);
        """
        
        async with self.engine.begin() as conn:
            await conn.execute(create_tables_sql)
    
    # ===========================================
    # PASSWORD SECURITY & VALIDATION
    # ===========================================
    
    def validate_password_strength(self, password: str) -> Tuple[bool, List[str]]:
        """Enterprise password validation with detailed feedback"""
        errors = []
        
        if len(password) < self.config.PASSWORD_MIN_LENGTH:
            errors.append(f"Password must be at least {self.config.PASSWORD_MIN_LENGTH} characters")
        
        if self.config.PASSWORD_REQUIRE_UPPERCASE and not any(c.isupper() for c in password):
            errors.append("Password must contain at least one uppercase letter")
        
        if self.config.PASSWORD_REQUIRE_LOWERCASE and not any(c.islower() for c in password):
            errors.append("Password must contain at least one lowercase letter")
        
        if self.config.PASSWORD_REQUIRE_NUMBERS and not any(c.isdigit() for c in password):
            errors.append("Password must contain at least one number")
        
        if self.config.PASSWORD_REQUIRE_SPECIAL:
            special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
            if not any(c in special_chars for c in password):
                errors.append("Password must contain at least one special character")
        
        # Check for common patterns
        if password.lower() in ['password', '123456', 'admin', 'qwerty']:
            errors.append("Password is too common")
        
        return len(errors) == 0, errors
    
    def hash_password(self, password: str) -> str:
        """Hash password with enterprise-grade security"""
        return self.pwd_context.hash(password)
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify password against hash with timing attack protection"""
        return self.pwd_context.verify(plain_password, hashed_password)
    
    # ===========================================
    # MULTI-FACTOR AUTHENTICATION
    # ===========================================
    
    def generate_mfa_secret(self) -> str:
        """Generate MFA secret for TOTP"""
        return pyotp.random_base32()
    
    def generate_mfa_qr_code(self, email: str, secret: str) -> str:
        """Generate QR code for MFA setup"""
        totp_uri = pyotp.totp.TOTP(secret).provisioning_uri(
            name=email,
            issuer_name=self.config.MFA_ISSUER
        )
        
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(totp_uri)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        return base64.b64encode(buffer.getvalue()).decode()
    
    def verify_mfa_token(self, secret: str, token: str) -> bool:
        """Verify MFA token with window tolerance"""
        totp = pyotp.TOTP(secret)
        return totp.verify(token, valid_window=1)  # Allow 30s window
    
    def generate_backup_codes(self, count: int = 8) -> List[str]:
        """Generate backup codes for MFA recovery"""
        return [secrets.token_hex(4).upper() for _ in range(count)]
    
    # ===========================================
    # JWT TOKEN MANAGEMENT
    # ===========================================
    
    def create_access_token(self, user_data: Dict[str, Any]) -> str:
        """Create JWT access token with enterprise claims"""
        to_encode = user_data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=self.config.ACCESS_TOKEN_EXPIRE_MINUTES
        )
        
        to_encode.update({
            "exp": expire,
            "iat": datetime.now(timezone.utc),
            "type": "access",
            "iss": self.config.MFA_ISSUER,
            "aud": "cognitive-infrastructure"
        })
        
        return jwt.encode(to_encode, self.config.SECRET_KEY, algorithm=self.config.ALGORITHM)
    
    def create_refresh_token(self, user_id: str) -> str:
        """Create long-lived refresh token"""
        to_encode = {
            "user_id": user_id,
            "type": "refresh",
            "exp": datetime.now(timezone.utc) + timedelta(days=self.config.REFRESH_TOKEN_EXPIRE_DAYS),
            "iat": datetime.now(timezone.utc),
            "jti": secrets.token_urlsafe(32)  # JWT ID for tracking
        }
        
        return jwt.encode(to_encode, self.config.SECRET_KEY, algorithm=self.config.ALGORITHM)
    
    def verify_token(self, token: str) -> Dict[str, Any]:
        """Verify and decode JWT token with comprehensive validation"""
        try:
            payload = jwt.decode(
                token, 
                self.config.SECRET_KEY, 
                algorithms=[self.config.ALGORITHM],
                audience="cognitive-infrastructure",
                issuer=self.config.MFA_ISSUER
            )
            return payload
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")
    
    # ===========================================
    # SESSION MANAGEMENT
    # ===========================================
    
    async def create_session(self, user_id: str, ip_address: str, user_agent: str) -> Dict[str, str]:
        """Create enterprise session with comprehensive tracking"""
        session_token = secrets.token_urlsafe(32)
        refresh_token = self.create_refresh_token(user_id)
        
        # Store session in Redis for fast access
        session_data = {
            "user_id": user_id,
            "ip_address": ip_address,
            "user_agent": user_agent,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_accessed": datetime.now(timezone.utc).isoformat(),
            "is_active": "true"
        }
        
        await self.redis_client.hset(f"session:{session_token}", mapping=session_data)
        await self.redis_client.expire(f"session:{session_token}", 
                                     self.config.SESSION_TIMEOUT_MINUTES * 60)
        
        # Log session creation
        await self.log_security_event(
            user_id=user_id,
            event_type="session_created",
            event_category="authentication",
            severity="info",
            description="New user session created",
            ip_address=ip_address,
            user_agent=user_agent
        )
        
        return {
            "session_token": session_token,
            "refresh_token": refresh_token
        }
    
    async def validate_session(self, session_token: str) -> Optional[Dict[str, Any]]:
        """Validate session with comprehensive security checks"""
        session_data = await self.redis_client.hgetall(f"session:{session_token}")
        
        if not session_data:
            return None
        
        # Update last accessed time
        await self.redis_client.hset(
            f"session:{session_token}", 
            "last_accessed", 
            datetime.now(timezone.utc).isoformat()
        )
        
        return session_data
    
    async def revoke_session(self, session_token: str, reason: str = "manual_logout"):
        """Revoke session with audit trail"""
        session_data = await self.redis_client.hgetall(f"session:{session_token}")
        
        if session_data:
            await self.log_security_event(
                user_id=session_data.get("user_id"),
                event_type="session_revoked",
                event_category="authentication",
                severity="info",
                description=f"Session revoked: {reason}",
                ip_address=session_data.get("ip_address"),
                user_agent=session_data.get("user_agent")
            )
        
        await self.redis_client.delete(f"session:{session_token}")
    
    # ===========================================
    # ROLE-BASED ACCESS CONTROL (RBAC)
    # ===========================================
    
    def get_role_permissions(self, role: UserRole) -> Dict[str, List[str]]:
        """Get permissions for user role"""
        role_permissions = {
            UserRole.SUPER_ADMIN: {
                "agents": ["create", "read", "update", "delete", "execute", "admin"],
                "users": ["create", "read", "update", "delete", "admin"],
                "system": ["read", "update", "admin"],
                "security": ["read", "update", "admin"],
                "monitoring": ["read", "admin"]
            },
            UserRole.ADMIN: {
                "agents": ["create", "read", "update", "delete", "execute"],
                "users": ["create", "read", "update"],
                "system": ["read", "update"],
                "security": ["read"],
                "monitoring": ["read"]
            },
            UserRole.MANAGER: {
                "agents": ["create", "read", "update", "execute"],
                "users": ["read"],
                "system": ["read"],
                "monitoring": ["read"]
            },
            UserRole.DEVELOPER: {
                "agents": ["create", "read", "update", "execute"],
                "system": ["read"],
                "monitoring": ["read"]
            },
            UserRole.ANALYST: {
                "agents": ["read", "execute"],
                "monitoring": ["read"]
            },
            UserRole.USER: {
                "agents": ["read", "execute"]
            },
            UserRole.READONLY: {
                "agents": ["read"]
            },
            UserRole.GUEST: {}
        }
        
        return role_permissions.get(role, {})
    
    def check_permission(self, user_role: UserRole, resource: str, action: str) -> bool:
        """Check if user has permission for resource action"""
        permissions = self.get_role_permissions(user_role)
        resource_permissions = permissions.get(resource, [])
        return action in resource_permissions
    
    # ===========================================
    # SECURITY MONITORING & AUDIT
    # ===========================================
    
    async def log_security_event(self, 
                                user_id: str = None,
                                session_id: str = None,
                                event_type: str = None,
                                event_category: str = None,
                                severity: str = "info",
                                description: str = None,
                                ip_address: str = None,
                                user_agent: str = None,
                                resource_accessed: str = None,
                                action_performed: str = None,
                                risk_score: int = 0,
                                threat_indicators: Dict = None):
        """Comprehensive security event logging"""
        
        event_data = {
            "id": secrets.token_urlsafe(16),
            "user_id": user_id,
            "session_id": session_id,
            "event_type": event_type,
            "event_category": event_category,
            "severity": severity,
            "description": description,
            "ip_address": ip_address,
            "user_agent": user_agent,
            "resource_accessed": resource_accessed,
            "action_performed": action_performed,
            "risk_score": risk_score,
            "threat_indicators": threat_indicators or {},
            "created_at": datetime.now(timezone.utc).isoformat()
        }
        
        # Log to structured logger
        logger.info("Security event logged", **event_data)
        
        # Store in Redis for real-time monitoring
        await self.redis_client.lpush("security_events", str(event_data))
        await self.redis_client.ltrim("security_events", 0, 10000)  # Keep last 10k events
        
        # TODO: Store in database for long-term retention
        # await self._store_audit_event(event_data)
    
    async def detect_suspicious_activity(self, user_id: str, ip_address: str) -> int:
        """Advanced suspicious activity detection"""
        risk_score = 0
        
        # Check for multiple failed logins
        failed_attempts = await self.redis_client.get(f"failed_attempts:{ip_address}")
        if failed_attempts and int(failed_attempts) > 3:
            risk_score += 30
        
        # Check for unusual IP address
        recent_ips = await self.redis_client.smembers(f"user_ips:{user_id}")
        if ip_address not in recent_ips and len(recent_ips) > 0:
            risk_score += 20
        
        # Check for unusual time access
        current_hour = datetime.now().hour
        if current_hour < 6 or current_hour > 22:  # Outside business hours
            risk_score += 10
        
        # Store IP for future reference
        await self.redis_client.sadd(f"user_ips:{user_id}", ip_address)
        await self.redis_client.expire(f"user_ips:{user_id}", 86400 * 30)  # 30 days
        
        return risk_score
    
    # ===========================================
    # RATE LIMITING & PROTECTION
    # ===========================================
    
    async def check_rate_limit(self, identifier: str, limit: int = None, window: int = None) -> bool:
        """Advanced rate limiting with sliding window"""
        limit = limit or self.config.RATE_LIMIT_REQUESTS
        window = window or self.config.RATE_LIMIT_WINDOW_MINUTES * 60
        
        current_time = int(datetime.now().timestamp())
        key = f"rate_limit:{identifier}"
        
        # Remove old entries
        await self.redis_client.zremrangebyscore(key, 0, current_time - window)
        
        # Count current requests
        current_count = await self.redis_client.zcard(key)
        
        if current_count >= limit:
            return False
        
        # Add current request
        await self.redis_client.zadd(key, {str(current_time): current_time})
        await self.redis_client.expire(key, window)
        
        return True
    
    async def increment_failed_attempts(self, identifier: str) -> int:
        """Track failed authentication attempts"""
        key = f"failed_attempts:{identifier}"
        attempts = await self.redis_client.incr(key)
        await self.redis_client.expire(key, self.config.LOCKOUT_DURATION_MINUTES * 60)
        
        return attempts
    
    async def reset_failed_attempts(self, identifier: str):
        """Reset failed attempt counter on successful login"""
        await self.redis_client.delete(f"failed_attempts:{identifier}")
    
    # ===========================================
    # ENTERPRISE AUTHENTICATION MIDDLEWARE
    # ===========================================
    
    async def get_current_user(self, 
                              credentials: HTTPAuthorizationCredentials = Security(HTTPBearer())):
        """Enterprise authentication middleware with comprehensive security"""
        
        if not credentials:
            raise HTTPException(
                status_code=401,
                detail="Authentication credentials required"
            )
        
        # Verify JWT token
        try:
            payload = self.verify_token(credentials.credentials)
            user_id = payload.get("user_id")
            
            if not user_id:
                raise HTTPException(status_code=401, detail="Invalid token payload")
            
            # Check if session is still valid
            session_token = payload.get("session_token")
            if session_token:
                session_data = await self.validate_session(session_token)
                if not session_data:
                    raise HTTPException(status_code=401, detail="Session expired")
            
            return payload
            
        except HTTPException:
            raise
        except Exception as e:
            logger.error("Authentication error", error=str(e))
            raise HTTPException(status_code=401, detail="Authentication failed")

# Global instance
enterprise_auth = EnterpriseAuthManager()

# Dependency injection for FastAPI
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(HTTPBearer())
) -> Dict[str, Any]:
    """FastAPI dependency for authentication"""
    return await enterprise_auth.get_current_user(credentials)

def require_permission(resource: str, action: str):
    """Decorator for permission-based access control"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Get current user from request context
            current_user = kwargs.get('current_user')
            if not current_user:
                raise HTTPException(status_code=401, detail="Authentication required")
            
            user_role = UserRole(current_user.get('role', 'user'))
            
            if not enterprise_auth.check_permission(user_role, resource, action):
                raise HTTPException(
                    status_code=403, 
                    detail=f"Insufficient permissions for {action} on {resource}"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

if __name__ == "__main__":
    # Example usage and testing
    auth_manager = EnterpriseAuthManager()
    
    # Test password validation
    password = "SecureP@ssw0rd123!"
    is_valid, errors = auth_manager.validate_password_strength(password)
    print(f"Password valid: {is_valid}, Errors: {errors}")
    
    # Test MFA setup
    secret = auth_manager.generate_mfa_secret()
    qr_code = auth_manager.generate_mfa_qr_code("user@example.com", secret)
    print(f"MFA Secret: {secret}")
    print(f"QR Code (base64): {qr_code[:100]}...")
