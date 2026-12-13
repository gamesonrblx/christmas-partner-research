"""Will You Bring a Girl Home This Christmas? Run with Python 3.9+.
No third-party packages. All input is published aggregate data.
Percentages use a 0-100 scale. No synthetic participants or counts.
Source numbers follow the paper. The code prints the derived results.
"""
from itertools import accumulate, product
from math import sqrt
from statistics import mean

# [1] Temple, first graphic, in order. Immediate is coded zero.
months = [0,1,3,6,12,18,24]
mass = [3,10,30,39,15,1,2]
first_home = 17  # respondents in relationships, base undisclosed
official, pressure, regret = 72,24,26
withheld, judged = 24,20
# [2] YouGov 2010: label, raw base, weighted base, partner's family %
gb = [('All adults',1916,1916,10),('Male',918,932,13),('Female',998,984,7),
      ('18-24',132,229,9),('25-39',449,493,20),('40-59',793,658,9),
      ('60+',542,536,2),('ABC1',1194,1075,11),('C2DE',692,811,9),
      ('London',260,246,11),('Rest of South',633,626,10),
      ('Midlands / Wales',373,410,7),('North',476,466,13),('Scotland',174,168,8)]
# [3] YouGov Eurotrack 2014: country, full raw base, majority with partner's family %
eu = [('Great Britain',1641,6),('Germany',1032,4),('France',1009,8),
      ('Denmark',1015,10),('Sweden',1016,8),('Finland',876,6),('Norway',550,7)]
# [4] Altiant pp. 3-4: market, raw base, company %, venue %
venue = [('UK',205,21,9),('US',207,22,13)]
regions = gb[9:]
def span(v):
    return max(v)-min(v)
def disparity(p,w):
    center=sum(x*y for x,y in zip(p,w))/sum(w)
    mad=sum(abs(x-center)*y for x,y in zip(p,w))/sum(w)
    return center,mad
def contrast_se(a,b,d=1):
    # Reference calculation only, not a design-based standard error.
    return sqrt(d*sum(row[-1]*(100-row[-1])/row[1] for row in (a,b)))
def bounds(f,h):
    return max(0,f-h),min(f,100-h)
def run():
    assert sum(mass)==100 and sum(x[1] for x in regions)==1916
    print('US first home, official, pressure, withheld, regret, judged (%)',first_home,official,pressure,withheld,regret,judged)
    cdf=list(accumulate(mass))
    print('Threshold month, mass, cumulative %',list(zip(months,mass,cdf)))
    print('Median month',next(t for t,c in zip(months,cdf) if c>=50))
    print('6 months or later',sum(mass[3:]), 'rounding bounds',100-cdf[2]-1.5,100-cdf[2]+1.5)
    print('Pressure and regret overlap assuming same base',max(0,pressure+regret-100),min(pressure,regret))
    for label,n,f,h in venue:
        print(label,'company without venue bounds',bounds(f,h),'rounded conservative minimum',f-h-1)
    print('Unclassified grade base',gb[0][1]-sum(x[1] for x in gb[7:9]))
    p=[x[-1] for x in regions]
    w=[x[2] for x in regions]
    a=[x[-1] for x in gb[3:7]]
    print('GB age range',span(a),'grade gap',gb[7][-1]-gb[8][-1],'gender gap',gb[1][-1]-gb[2][-1])
    print('GB weighted center / mean absolute deviation',disparity(p,w))
    print('GB equal center / mean absolute deviation',disparity(p,[1]*5))
    print('GB observed range, range if one region omitted',span(p),[span(p[:i]+p[i+1:]) for i in range(5)])
    print('GB rounding extrema',min(span(v) for v in product(*[(x-.5,x+.5) for x in p])),span(p)+1)
    print('Required TV, display / rounding floor',span(p)/span(a),(span(p)-1)/(span(a)+1))
    for d in (1,2):
        print('Reference SE with variance multiplier',d,contrast_se(regions[3],regions[2],d))
    z=[x[-1] for x in eu]
    print('Eurotrack full n, mean, range, MAD',sum(x[1] for x in eu),mean(z),span(z),mean(abs(x-mean(z)) for x in z))
    print('European ranges leaving one out',[span(z[:i]+z[i+1:]) for i in range(len(z))])
    assert sum(w)==1916 and cdf[3]==82 and span(p)==6 and mean(z)==7
    for row in gb+eu+venue: assert row[1]>0
if __name__=='__main__':
    run()
