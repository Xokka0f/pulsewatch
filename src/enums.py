from enum import Enum


class MonitorStatus(Enum):
    UP = 'up'
    DOWN = 'down'
    PAUSED = 'paused'
    PENDING = 'pending'