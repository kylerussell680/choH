import scipy
from math import log
from .utilities.compose import compose

def choH(data) : return list(map(compose(float,log,lambda i : scipy.stats.kstest(data[-i:],data[:-i]).pvalue),range(1,len(data))))
