import sys, os, itertools, numpy as np, warnings
warnings.filterwarnings('ignore')
RT = sys.argv[1]
sys.path.insert(0, os.path.join(RT, 'blocked_art_uniform_safe'))
import w26_cert as W
G = 8
cells = np.array(list(itertools.combinations_with_replacement(range(G), 4)), float)
XIl = cells / G; XIh = (cells + 1) / G
for case, Ke in (('b9', 4), ('b27', 6)):
    for eta in (1e-9, 0.1, 0.2, 0.3):
        rf, g, h = W.far_bound_chunked(XIl, XIh, eta, case, Ke)
        print(case, eta, 'max rf=%.4f median=%.4f min=%.4f' % (rf.max(), np.median(rf), rf.min()), flush=True)
