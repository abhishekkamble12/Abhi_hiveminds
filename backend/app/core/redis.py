import logging
import json
import time
from typing import Any, Optional
from app.core.config import settings

logger = logging.getLogger(__name__)

class MockRedisClient:
    def __init__(self):
        self._cache = {}
        self._expires = {}
        logger.info("ℹ️ Using in-memory fallback cache instead of Redis.")

    async def ping(self):
        return True

    async def get(self, key: str) -> Optional[Any]:
        now = time.time()
        if key in self._cache:
            if key in self._expires and self._expires[key] < now:
                # Expired
                del self._cache[key]
                del self._expires[key]
                return None
            val = self._cache[key]
            # Try parsing json if it was serialized
            if isinstance(val, str):
                try:
                    return json.loads(val)
                except ValueError:
                    return val
            return val
        return None

    async def set(self, key: str, value: Any, expire: int = None):
        # We can store as dict/lists directly or serialize to JSON-like structure
        # To avoid mutating cache issues, serialize/deserialize
        try:
            # Pydantic v2 support dict conversion
            if hasattr(value, "model_dump"):
                serialized = json.dumps(value.model_dump())
            elif hasattr(value, "dict"):
                serialized = json.dumps(value.dict())
            elif isinstance(value, (list, dict, str, int, float, bool)):
                serialized = json.dumps(value)
            else:
                serialized = value
        except Exception:
            serialized = value

        self._cache[key] = serialized
        if expire:
            self._expires[key] = time.time() + expire
        elif key in self._expires:
            del self._expires[key]
        return True

    async def delete(self, key: str):
        # Handle wildcards if any
        if "*" in key:
            prefix = key.replace("*", "")
            keys_to_del = [k for k in self._cache.keys() if k.startswith(prefix)]
            for k in keys_to_del:
                self._cache.pop(k, None)
                self._expires.pop(k, None)
        else:
            self._cache.pop(key, None)
            self._expires.pop(key, None)
        return True

    async def close(self):
        pass

# Initialize client
redis_client = MockRedisClient()
