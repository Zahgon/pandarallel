import itertools
from typing import Any, Callable, Dict, Iterable, Iterator, List, Tuple, Union, cast

import pandas as pd
from pandas.core.groupby.generic import DataFrameGroupBy as PandasDataFrameGroupBy

from ..utils import chunk, df_indexed_like, get_pandas_version
from .generic import DataType


class DataFrameGroupBy:
    class Apply(DataType):



