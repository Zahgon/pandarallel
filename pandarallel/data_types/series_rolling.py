from typing import Any, Callable, Dict, Iterable, Iterator

import pandas as pd
from pandas.core.window.rolling import Rolling

from ..utils import chunk
from .generic import DataType


class SeriesRolling:
    class Apply(DataType):



