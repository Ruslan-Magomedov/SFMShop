_cache = {}


def get(key):
    return _cache.get(key)


def sett(key, value):
    _cache[key] = value
