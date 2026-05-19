import multiprocessing
from typing import Any, Callable, Dict, Iterable, Iterator, List, Tuple

import pandas as pd
from pandas.core.window.expanding import ExpandingGroupby as PandasExpandingGroupby

from ..utils import WorkerStatus, chunk, get_pandas_version
from .generic import DataType


class ExpandingGroupBy:
    class Apply(DataType):



