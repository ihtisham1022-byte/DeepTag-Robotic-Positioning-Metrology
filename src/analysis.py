"""Reference implementation of manuscript equations; not original acquisition software."""
import numpy as np

def rigid_fit(source, target):
    a,b=np.asarray(source,float),np.asarray(target,float)
    if a.shape != b.shape or a.ndim != 2 or a.shape[1]!=3 or len(a)<3: raise ValueError("Need paired Nx3 positions")
    x,y=a-a.mean(0),b-b.mean(0)
    if min(np.linalg.matrix_rank(x),np.linalg.matrix_rank(y))<2: raise ValueError("Degenerate geometry")
    u,s,v=np.linalg.svd(x.T@y)
    d=np.eye(3); d[-1,-1]=np.linalg.det(v.T@u.T)
    r=v.T@d@u.T
    return r,b.mean(0)-r@a.mean(0)

def reference_tag(local_markers, measured_markers, offset):
    r,t=rigid_fit(local_markers,measured_markers)
    return r@np.asarray(offset)+t

def interpolate(times, positions, query):
    times,positions,query=map(np.asarray,(times,positions,query))
    if np.any(np.diff(times)<=0) or np.any(query<times[0]) or np.any(query>times[-1]): raise ValueError("Invalid time range")
    return np.column_stack([np.interp(query,times,positions[:,i]) for i in range(3)])

def metrics(camera, reference, rotation, translation, window=50):
    e=np.asarray(camera)@rotation.T+translation-np.asarray(reference)
    n=len(e)//window
    if n<1: raise ValueError("Insufficient samples")
    blocks=np.linalg.norm(e[:n*window].reshape(n,window,3).mean(1),axis=1)
    return dict(rmse_mm=float(np.sqrt(np.mean(np.sum(e**2,axis=1)))),mean_mm=float(blocks.mean()),p95_mm=float(np.percentile(blocks,95)),median_mm=float(np.median(blocks)),iqr_mm=float(np.percentile(blocks,75)-np.percentile(blocks,25)),blocks=n)

def uncertainty(rotation, vision_mean_cov, extrinsic_cov, reference_cov):
    return float(np.sqrt(np.trace(rotation@vision_mean_cov@rotation.T+extrinsic_cov+reference_cov)))
