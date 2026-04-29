import pandas as pd

regions=pd.DataFrame([
 {"region":"Punjab","stock":1200,"demand":800},
 {"region":"Bihar","stock":300,"demand":900},
 {"region":"MP","stock":700,"demand":600}
])

def redistribute():
    surplus=regions[regions.stock>regions.demand]
    shortage=regions[regions.stock<regions.demand]

    plans=[]
    for _,s in surplus.iterrows():
        extra=s.stock-s.demand
        for idx,d in shortage.iterrows():
            need=d.demand-d.stock
            move=min(extra,need)
            if move>0:
                plans.append({"from":s.region,"to":d.region,"qty":move})
                extra-=move
                if extra<=0: break
    return plans