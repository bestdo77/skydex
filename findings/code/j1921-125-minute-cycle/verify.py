"""Reproduce the period searches and phase plots from the included measurements."""
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

folder = Path(__file__).resolve().parent
data = pd.read_csv(folder/"measurements.csv")
feature = 0.4737533
def peak(a, lo=0.002, hi=80.0):
    ls = LombScargle(a.t, a.mag, a.sigma)
    step = 1/(7*np.ptp(a.t.to_numpy()))
    freq, power = ls.autopower(minimum_frequency=lo, maximum_frequency=hi,
                               samples_per_peak=7, method="fast")
    candidates = np.nonzero((power[1:-1] > power[:-2]) & (power[1:-1] > power[2:]))[0]+1
    best = []
    for k in candidates[np.argsort(power[candidates])[-10:]]:
        f = freq[k]
        opt = minimize_scalar(lambda u: -ls.power(u,method="cython"),
                              bounds=(f-step, f+step), method="bounded",
                              options={"xatol":1e-11})
        best.append((-opt.fun, opt.x))
    return max(best)[1]

def fit(a,f):
    t = a.t.to_numpy()
    y = a.mag.to_numpy()
    e = a.sigma.to_numpy()
    x = np.stack([np.ones_like(t),np.sin(2*np.pi*f*t),np.cos(2*np.pi*f*t)],axis=1)
    b = np.linalg.lstsq(x/e[:,None],y/e,rcond=None)[0]
    return b, 1-np.sum(((y-x@b)/e)**2)/np.sum(((y-np.average(y,weights=e**-2))/e)**2)

def model(t,b):
    return b[0]+b[1]*np.sin(2*np.pi*t)+b[2]*np.cos(2*np.pi*t)

def gain(a,f,b):
    w = a.sigma.to_numpy()**-2
    y = a.mag.to_numpy()
    pred = model(a.t.to_numpy()*f,b)
    pred += np.average(y-pred,weights=w)
    return 1-np.sum(w*(y-pred)**2)/np.sum(w*(y-np.average(y,weights=w))**2)

fig,axes=plt.subplots(1,3,figsize=(12.6,4.45))
print("Series, N, peak period and half periods (min), power, power at feature, amplitude (mag)")
for j,(name,color) in enumerate(zip(["G","zg","zr","zi"],["#245484","#087661","#af4a23","#505050"])):
    a=data[data.band==name].sort_values("t")
    if len(a)<40: continue
    n=len(a)//2
    f=peak(a)
    b,p=fit(a,f)
    print(name,len(a),*[round(1440/u,6) for u in (f,peak(a[:n]),peak(a[n:]))],
          round(p,4),round(fit(a,feature)[1],4),round(2*np.hypot(*b[1:]),4))
    if j==0: ref=f
    if j==3: continue
    test=data[data.band==name+"2"]
    if len(test)>2: print("Other field", name,len(test),round(gain(test,f,b),4))
    b,p=fit(a,ref)
    print("At Gaia peak",name,round(p,4))
    shift=np.arctan2(b[2],b[1])/(2*np.pi)
    ax=axes[j]
    ph=(a.t*ref+shift)%1
    ax.scatter(ph,a.mag-b[0],s=14,alpha=.54,c=color,linewidths=0)
    grid=np.linspace(0,1,401)
    ax.plot(grid,model(grid-shift,b)-b[0],color="#102b3c",lw=2)
    ax.set_xlim(0,1)
    ax.set_xticks(np.arange(0,1.01,.25))
    ax.set_title(("Gaia G" if not j else "ZTF "+name[1])+"   /   "+str(len(a))+" points",loc="left",color=color,weight="bold")
    ax.grid(alpha=.14)
    ax.spines[["top","right"]].set_visible(False)
    ax.set_xlabel("Phase")
    ax.invert_yaxis()
axes[0].set_ylabel("Relative magnitude (brighter up)")
fig.suptitle("J1921−1118    /    %.5f minutes from Gaia G"%(1440/ref),x=.065,ha="left",fontsize=17,weight="bold")
fig.text(.065,.038,"Each band uses the Gaia period. Phase origins and mean magnitudes are fitted separately. The vertical scales differ.",fontsize=10)
fig.subplots_adjust(left=.065,right=.98,top=.78,bottom=.21,wspace=.29)
image=folder.parents[1]/"assets"/folder.name/"fold.webp"
image.parent.mkdir(parents=True,exist_ok=True)
fig.savefig(image,dpi=145)
