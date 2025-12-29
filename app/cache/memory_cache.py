"""In-memory cache implementation."""

import time
import logging
from typing import Any, Optional, Tuple
from collections import OrderedDict

logger = logging.getLogger(__name__)


class MemoryCache:
    """Simple in-memory cache with TTL support."""
    
    def __init__(self, default_ttl: int = 300):
        """
        Initialize memory cache.
        
        Args:
            default_ttl: Default time-to-live in seconds
        """
        self.cache: OrderedDict[str, Tuple[Any, float]] = OrderedDict()
        self.default_ttl = default_ttl
        self.max_size = 1000  # Maximum number of cached items
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache if it exists and hasn't expired.
        
        Args:
            key: Cache key
        
        Returns:
            Cached value or None if not found/expired
        """
        if key not in self.cache:
            return None
        
        value, expiry = self.cache[key]
        
        if time.time() > expiry:
            # Expired, remove it
            del self.cache[key]
            logger.debug(f"Cache key '{key}' expired")
            return None
        
        # Move to end (LRU)
        self.cache.move_to_end(key)
        logger.debug(f"Cache hit for key '{key}'")
        return value
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """
        Store value in cache with TTL.
        
        Args:
            key: Cache key
            value: Value to cache
            ttl: Time-to-live in seconds (uses default if None)
        """
        ttl = ttl or self.default_ttl
        expiry = time.time() + ttl
        
        # Remove oldest if at max size
        if len(self.cache) >= self.max_size and key not in self.cache:
            self.cache.popitem(last=False)
        
        self.cache[key] = (value, expiry)
        logger.debug(f"Cached key '{key}' with TTL {ttl}s")
    
    def delete(self, key: str) -> None:
        """Delete a key from cache."""
        if key in self.cache:
            del self.cache[key]
            logger.debug(f"Deleted cache key '{key}'")
    
    def clear(self) -> None:
        """Clear all cached items."""
        self.cache.clear()
        logger.debug("Cache cleared")
    
    def size(self) -> int:
        """Get current cache size."""
        return len(self.cache)

