"""Rate limiting middleware."""

import time
from collections import defaultdict
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import logging

from app.config import settings

logger = logging.getLogger(__name__)


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Rate limiting middleware using sliding window."""
    
    def __init__(self, app):
        super().__init__(app)
        self.requests_per_minute: dict[str, list[float]] = defaultdict(list)
        self.requests_per_hour: dict[str, list[float]] = defaultdict(list)
        self.rate_limit_per_minute = settings.rate_limit_per_minute
        self.rate_limit_per_hour = settings.rate_limit_per_hour
    
    async def dispatch(self, request: Request, call_next):
        """Check rate limits before processing request."""
        # Get client identifier (IP address)
        client_ip = request.client.host if request.client else "unknown"
        
        current_time = time.time()
        
        # Clean old entries (older than 1 minute)
        self.requests_per_minute[client_ip] = [
            req_time for req_time in self.requests_per_minute[client_ip]
            if current_time - req_time < 60
        ]
        
        # Clean old entries (older than 1 hour)
        self.requests_per_hour[client_ip] = [
            req_time for req_time in self.requests_per_hour[client_ip]
            if current_time - req_time < 3600
        ]
        
        # Check minute limit
        if len(self.requests_per_minute[client_ip]) >= self.rate_limit_per_minute:
            logger.warning(f"Rate limit exceeded (per minute) for {client_ip}")
            raise HTTPException(
                status_code=429,
                detail=f"Rate limit exceeded. Maximum {self.rate_limit_per_minute} requests per minute."
            )
        
        # Check hour limit
        if len(self.requests_per_hour[client_ip]) >= self.rate_limit_per_hour:
            logger.warning(f"Rate limit exceeded (per hour) for {client_ip}")
            raise HTTPException(
                status_code=429,
                detail=f"Rate limit exceeded. Maximum {self.rate_limit_per_hour} requests per hour."
            )
        
        # Record request
        self.requests_per_minute[client_ip].append(current_time)
        self.requests_per_hour[client_ip].append(current_time)
        
        # Process request
        response = await call_next(request)
        
        # Add rate limit headers
        response.headers["X-RateLimit-Limit-Minute"] = str(self.rate_limit_per_minute)
        response.headers["X-RateLimit-Remaining-Minute"] = str(
            self.rate_limit_per_minute - len(self.requests_per_minute[client_ip])
        )
        response.headers["X-RateLimit-Limit-Hour"] = str(self.rate_limit_per_hour)
        response.headers["X-RateLimit-Remaining-Hour"] = str(
            self.rate_limit_per_hour - len(self.requests_per_hour[client_ip])
        )
        
        return response

