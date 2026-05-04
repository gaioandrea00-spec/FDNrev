import numpy as np

def compute_t60(ir, fs, t_min=0.05):
    h = ir.astype(np.float64)
    energy = h**2

    #Schroeder integral normalized
    sch = np.cumsum(energy[::-1])[::-1] 
    sch /= sch[0] 
    
    #Conversion in db
    sch_db = 10 * np.log10(np.maximum(sch, 1e-12))  
    t = np.arange(len(sch_db)) / fs 

    #Choosing interval for linear regression sch_db = mt + q
    interval = (t >= t_min) & (-35 <= sch_db) & (sch_db <= -5) 
    if np.sum(interval) < 10:
        raise RuntimeError("IR troppo corta o decadimento troppo rapido")
    
    # linear regression 
    m, q = np.polyfit(t[interval], sch_db[interval], 1) 
    T30 = -30 / m
    T60_estimated = 2 * T30

    return T30, T60_estimated
