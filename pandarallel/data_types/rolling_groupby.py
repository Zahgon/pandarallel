import multiprocessing
from typing import Any, Callable, Dict, Iterable, Iterator, List, Tuple

import pandas as pd
from pandas.core.window.rolling import RollingGroupby as PandasRollingGroupby

from ..utils import WorkerStatus, chunk, get_pandas_version
from .generic import DataType


class RollingGroupBy:
    class Apply(DataType):



