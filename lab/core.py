import math,random
def sigmoid(z):return 1/(1+math.exp(-max(-60,min(60,z))))
def data(seed,n,shift):
    rng=random.Random(seed)
    rows=[]
    for _ in range(n):
        a,b=rng.gauss(shift,1),rng.gauss(-shift/2,1)
        y=int(.9*a-.65*b+rng.gauss(0,.3)>0)
        rows.append(([1.,a,b],y))
    return rows
def local_train(w,rows,epochs=3,lr=.2):
    w=list(w)
    for _ in range(epochs):
        grad=[0.]*len(w)
        for x,y in rows:
            e=sigmoid(sum(a*b for a,b in zip(w,x)))-y
            for j in range(len(w)):grad[j]+=e*x[j]
        w=[v-lr*g/len(rows) for v,g in zip(w,grad)]
    return w
def aggregate(updates):
    n=sum(size for _,size in updates)
    return [sum(model[j]*size for model,size in updates)/n for j in range(len(updates[0][0]))]
def accuracy(w,rows):
    return sum(int(sigmoid(sum(a*b for a,b in zip(w,x)))>=.5)==y for x,y in rows)/len(rows)
def run(payload):
    rounds=int(payload.get("rounds",20))
    if not 1<=rounds<=80:raise ValueError("Use 1–80 rounds")
    clients=[data(11,80,-1),data(12,120,0),data(13,200,1)]
    holdout=data(99,150,.25)
    w=[0.,0.,0.];history=[]
    for i in range(rounds):
        updates=[(local_train(w,client),len(client)) for client in clients]
        w=aggregate(updates)
        history.append({"round":i+1,"global_accuracy":accuracy(w,holdout),"scalar_parameters_aggregated":len(w)*len(clients)})
    central=local_train([0.,0.,0.],sum(clients,[]),epochs=rounds*3)
    return {"synthetic":True,"rounds":history,"federated_accuracy":accuracy(w,holdout),"centralized_accuracy":accuracy(central,holdout),"client_accuracies":[accuracy(w,c) for c in clients],"model_weights":w,"qualification":"Single-process FedAvg simulation; no formal privacy guarantees"}
