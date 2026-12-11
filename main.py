import bisect, glob
p, = glob.glob('/input/*')
o = open(f'/output{p[6:-2]}out', 'w')
for s in [*open(p)][2::2]:
    t = []
    for x in map(int, s.split()):
        i = bisect.bisect(t, x - 1)
        t[i:i + 1] = x,
    print(len(t), file=o)
