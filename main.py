import re,glob
f,=glob.glob('/in*/*')
open(f.replace('in','out'),'w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))