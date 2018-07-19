import numpy as np
from dataclasses import dataclass
@dataclass
class ForecastResult:
    model:str; preds:list; mape:float=0
def gen_demand(n=120,seed=42):
    rng=np.random.default_rng(seed); t=np.arange(n)
    return (100+.5*t+20*np.sin(2*np.pi*t/12)+rng.normal(0,8,n)).tolist()
def metrics(a,p):
    a,p=np.array(a),np.array(p); e=np.abs(a-p)
    return {"mape":round(float(np.mean(e/np.maximum(np.abs(a),1e-8))*100),2),"rmse":round(float(np.sqrt(np.mean((a-p)**2))),2)}
class HoltWinters:
    def __init__(s,a=.3,b=.1,g=.1,m=12): s.a,s.b,s.g,s.m=a,b,g,m
    def fit(s,data):
        s.data=list(data); m=s.m; s.level=np.mean(data[:m]); s.trend=(np.mean(data[m:2*m])-np.mean(data[:m]))/m if len(data)>=2*m else 0
        s.seasonal=[data[i]-s.level for i in range(m)]; s.fitted=[]
        for t in range(len(data)):
            si=t%m; p=s.level+s.trend+s.seasonal[si]; s.fitted.append(p)
            nl=s.a*(data[t]-s.seasonal[si])+(1-s.a)*(s.level+s.trend)
            s.trend=s.b*(nl-s.level)+(1-s.b)*s.trend; s.seasonal[si]=s.g*(data[t]-nl)+(1-s.g)*s.seasonal[si]; s.level=nl
        return s
    def predict(s,h=12):
        return ForecastResult("HoltWinters",[round(s.level+s.trend*(i+1)+s.seasonal[(len(s.data)+i)%s.m],2) for i in range(h)])
if __name__=="__main__":
    d=gen_demand(); hw=HoltWinters().fit(d[:108]); r=hw.predict(12)
    print(f"MAPE={metrics(d[108:],r.preds)['mape']}% Forecasts={r.preds[:4]}...")
