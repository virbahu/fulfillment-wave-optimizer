import numpy as np
def plan_waves(orders, n_waves=4, n_pickers=10, picks_per_hour=50):
    wave_capacity=n_pickers*picks_per_hour*2
    sorted_orders=sorted(orders,key=lambda o:o["cutoff_time"])
    waves=[{"orders":[],"total_picks":0,"cutoff":0} for _ in range(n_waves)]
    for order in sorted_orders:
        picks=order["lines"]
        best_wave=None; best_util=float('inf')
        for i,w in enumerate(waves):
            if w["total_picks"]+picks<=wave_capacity:
                remaining=wave_capacity-w["total_picks"]-picks
                if remaining<best_util: best_util=remaining; best_wave=i
        if best_wave is not None:
            waves[best_wave]["orders"].append(order["id"])
            waves[best_wave]["total_picks"]+=picks
            waves[best_wave]["cutoff"]=max(waves[best_wave]["cutoff"],order["cutoff_time"])
    results=[]
    for i,w in enumerate(waves):
        if w["orders"]:
            est_time=w["total_picks"]/(n_pickers*picks_per_hour)
            results.append({"wave":i+1,"orders":len(w["orders"]),"total_picks":w["total_picks"],
                           "utilization":round(w["total_picks"]/wave_capacity*100,1),
                           "est_hours":round(est_time,1)})
    return results
if __name__=="__main__":
    rng=np.random.default_rng(42)
    orders=[{"id":f"ORD-{i:03d}","lines":int(rng.poisson(5)+1),"cutoff_time":rng.choice([14,16,18,20])} for i in range(80)]
    for w in plan_waves(orders): print(w)
