import glob,re
p,=glob.glob('/input/*');open(f'/output{p[6:-2]}out',"w").write(str(sum(map(int,re.findall('took=(\d{1,30})ms',open(p).read())))))