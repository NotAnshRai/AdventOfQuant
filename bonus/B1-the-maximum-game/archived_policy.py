def strategy(x):
    if x <= 62:
        return 68
    if x <= 71:
        return 69
    if x <= 74:
        return 73
    if x <= 76:
        return 74
    if x <= 78:
        return 82
    if x <= 82:
        return 83
    if x == 83:
        return 86
    if x <= 86:
        return 87
    if x <= 89:
        return 88
    if x == 90:
        return 90
    if x <= 97:
        return 91
    return 92
