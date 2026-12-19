import random;
import numpy as np;

def roll(luck: float = 0.0):
    return np.clip(0.0, 1.0, random.random() + luck)

def chance(p: float, luck: float = 0.0):
    return roll(luck) < p

def roll_range(min: float, max: float, luck: float = 0.0):
    return np.clip(min, max, roll(luck) * (max - min) + min)

def roll_irange(min: int, max: int, luck: float = 0.0):
    return np.clip(min, max, int(roll(luck) * (max - min + 1) + min))