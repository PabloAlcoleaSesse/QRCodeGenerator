from enum import Enum

class AlignmentPattern (Enum):
    v1 = (18,)  # single-element tuple
    v2 = (22,)
    v3 = (26,)
    v4 = (30,)
    v5 = (34,)
    v10 = (28, 50)
    v20 = (34, 62, 90)
    v40 = (30, 58, 86, 114, 142, 170)