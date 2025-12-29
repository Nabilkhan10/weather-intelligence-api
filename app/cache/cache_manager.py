"""Cache manager that abstracts cache implementation."""

import logging
from typing import Any, Optional
from app.config import settings
from app.cache.memory_cache import MemoryCache

logger = logging.getLogger(__name__)


class CacheManager:
    """Manages caching with support for different backends."""
    
    def __init__(self):
        """Initialize cache manager based on configuration."""
        if settings.cache_type == "redis" and settings.redis_url:
            try:
                import redis
                self.cache = redis.from_url(settings.redis_url, decode_responses=True)
                self._redis_available = True
                logger.info("Using Redis cache")
            except ImportError:
                logger.warning("Redis not available, falling back to memory cache")
                self.cache = MemoryCache(default_ttl=settings.cache_ttl)
                self._redis_available = False
            except Exception as e:
                logger.error(f"Failed to connect to Redis: {e}, using memory cache")
                self.cache = MemoryCache(default_ttl=settings.cache_ttl)
                self._redis_available = False
        else:
            self.cache = MemoryCache(default_ttl=settings.cache_ttl)
            self._redis_available = False
            logger.info("Using in-memory cache")
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        try:
            if self._redis_available:
                import json
                value = self.cache.get(key)
                return json.loads(value) if value else None
            else:
                return self.cache.get(key)
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Store value in cache."""
        try:
            ttl = ttl or settings.cache_ttl
            if self._redis_available:
                import json
                self.cache.setex(key, ttl, json.dumps(value))
            else:
                self.cache.set(key, value, ttl=ttl)
        except Exception as e:
            logger.error(f"Cache set error: {e}")
    
    def delete(self, key: str) -> None:
        """Delete key from cache."""
        try:
            if self._redis_available:
                self.cache.delete(key)
            else:
                self.cache.delete(key)
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
    
    def clear(self) -> None:
        """Clear all cache."""
        try:
            if self._redis_available:
                self.cache.flushdb()
            else:
                self.cache.clear()
        except Exception as e:
            logger.error(f"Cache clear error: {e}")


# Global cache instance
cache_manager = CacheManager()

