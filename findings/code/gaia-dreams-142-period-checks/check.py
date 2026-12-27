"""Recompute the period audit from the attached derived time series.
Python 3.9+, NumPy. Run python check.py from any directory.
The input columns of catalog.csv supply identity, coordinates and the
preselected frequency. No new frequency search takes place here.

Gaia G: use positive finite flux and flux error, one row per transit.
Times are the archive g_obs_time (days, offset 2455197.5, TCB).
Brightness is 2500 log10(flux / sample median) and error is
1085.7362 times the fractional flux uncertainty, in mmag.
DREAMS DR1: z-band difference light curves, time MJD - 60856 (days).
Brightness is minus difference flux after median removal, in native counts.
Positive finite errors, finite data and a six-scaled-MAD brightness cut.
The 1870706 series uses zero image flag and may include blended light.
For both surveys error is floored at half the per-series median error.
Do not combine absolute times or phases across the two time standards.

Fixed-frequency comparison. Fit offset, cosine and sine by weighted least
squares. Use first floor(N/2) samples for H1 and the remainder for H2.
A held-half score compares transferred sine and cosine coefficients with
a constant, refitting only the mean to the evaluation half. Positive scores
mean lower weighted squared error. No frequency or phase tuning on each
test half. Selection and frequency estimation used the full series, so
these scores describe internal stability, not out-of-sample significance.
The control shuffles time labels within each half, keeping values and errors
paired, with no repetition of the original sample selection. It measures
a conditional baseline only. Reversing time would preserve periodicity.

Catalogue fields
row: join key to the six group files. Source prefix G = Gaia, D = DREAMS.
For D rows, Gaia IDs are positional leads only. Coordinates in degrees.
candidate_group: screening label, independent of the variability test.
rank: internal preselection group P0 or P1, not an astrophysical class.
prior_screen: prior_flag means earlier work or overlap had been flagged
by the project. unresolved includes unchecked entries. Neither gives priority.
skydex_mentions and reference_leads are pointers for review. An ID in a
catalogue, control list or discussion need not indicate a period match.
trial_cpd: selected photometric frequency in native cycles per day.
trial_s: 86400 / trial_cpd, not necessarily a physical or orbital period.
power: fraction of weighted variance explained by a single sinusoid.
dphase: H2 minus H1 maximum phase in cycles wrapped into [-0.5, 0.5).
Halves with low power have poorly constrained maximum phase.
"""
from pathlib import Path
import collections,csv,numpy as np
root=Path(__file__).resolve().parent
def fit(block):
    X,y,w=block
    X=X-np.average(X,axis=0,weights=w)
    y=y-np.average(y,weights=w)
    sw=np.sqrt(w)
    c=np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None)[0]
    return X,y,w,c,np.arctan2(c[1],c[0])/(2*np.pi)
def score(model,c):
    X,y,w,_,_=model
    return 1-(w@(y-X@c)**2)/(w@y**2)
def compare(h,k):
    return score(k,h[3]),score(h,k[3])
def audit(records,tables):
    rng=np.random.default_rng(142)
    for row in records:
        t,y,err=np.asarray(tables[row['row']]).T
        assert len(t)>=12 and np.all(np.diff(t)>=0) and np.all(err>0)
        f=float(row['trial_cpd'])
        th=2*np.pi*f*(t-t[0])
        X=np.column_stack((np.cos(th),np.sin(th)))
        w=err**-2
        A=fit((X,y,w))
        m=len(t)//2
        H,K=[fit((X[s],y[s],w[s])) for s in (slice(m),slice(m,None))]
        u,v=compare(H,K)
        control=0
        for _ in range(100):
            a,b=compare(fit((rng.permutation(X[:m]),y[:m],w[:m])),fit((rng.permutation(X[m:]),y[m:],w[m:])))
            control+=int(min(a,b)>0)
        r=dict(N=len(t),span_d=np.ptp(t),trial_s=86400/f,power=score(A,A[3]),H1_power=score(H,H[3]),H2_power=score(K,K[3]),dphase=(K[4]-H[4]+.5)%1-.5,H1_to_H2=u,H2_to_H1=v,both_improve=int(min(u,v)>0),shuffle_both=control)
        yield {k:str(z) if isinstance(z,int) else f'{z:.7f}' for k,z in r.items()}
def read():
    with open(root/'catalog.csv',encoding='utf8') as file:records=list(csv.DictReader(file))
    tables=collections.defaultdict(list)
    by_row={r['row']:r for r in records}
    for name in sorted({r['candidate_group'] for r in records}):
        with open(root/(name+'.csv'),encoding='utf8') as f:
            for r in csv.DictReader(f):
                entry=by_row[r['row']]
                assert entry['candidate_group']==name
                assert entry['source']==r['source'] and entry['band']==r['band']
                tables[r['row']].append([float(r[k]) for k in ('time_d','brightness','error')])
    assert all(len(tables[r['row']])==int(r['N']) for r in records)
    assert len(records)==len(tables)==len(set(r['source'] for r in records))==142
    return records,tables
if __name__=='__main__':
    rec,tables=read()
    for row,result in zip(rec,audit(rec,tables)):
        for k,v in result.items():
            assert abs(float(row[k])-float(v))<1.e-5,(row['source'],k,v)
    for label in ['all','G','z','P0','P1','prior_flag','unresolved']+sorted({r['candidate_group'] for r in rec}):
        a=[r for r in rec if label in ('all',r['band'],r['rank'],r['prior_screen'],r['candidate_group'])]
        print(label,len(a),'both improve',sum(int(r['both_improve']) for r in a),
              'mean shuffle',sum(int(r['shuffle_both']) for r in a)/100)
    print('Range in seconds',min(float(r['trial_s']) for r in rec),max(float(r['trial_s']) for r in rec))

