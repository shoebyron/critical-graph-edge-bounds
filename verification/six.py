"""Exact finite score from the paper. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
from collections import defaultdict
from copy import deepcopy
import json

ROOTS = {3: [0,1,3,7], 4: [0,1,3,7,11,12,13,15,30,31,63],
         2: [0,1], 1: [0], 0: [0]}
WIDTH = [3,2,2,1,1]
DIM = [4,6,20,8,16]
PARAMS = [(F('.68'),F('.84'),F('.064')), (F(1),F('2.2'),F('.052'))]
TARGET = F(9880500001,15000000000)
PAIRS = list(combinations(range(6),2))
BITS = {p: 1<<i for i,p in enumerate(PAIRS)}
FIVES = [sum(BITS[p] for p in combinations(s,2)) for s in combinations(range(6),5)]

def need(b, msg):
    if not b:
        raise ValueError(msg)

def positive(M, n):
    need(len(M)==n and all(len(row)==n for row in M), 'dimension')
    need(all(type(x) is int for row in M for x in row), 'entry type')
    need(M==list(map(list,zip(*M))), 'symmetry')
    # LDL^T over Q, unit diagonal in L. Only lower half needed.
    L = [[F(int(i==j)) for j in range(n)] for i in range(n)]
    D = []
    for i in range(n):
        for j in range(i+1):
            v = M[i][j]-sum(L[i][k]*D[k]*L[j][k] for k in range(j))
            if i==j:
                need(v>0, 'pivot')
                D.append(v)
            else:
                L[i][j]=F(v,D[j])
    need(all(sum(L[i][k]*D[k]*L[j][k] for k in range(n))==M[i][j]
             for i in range(n) for j in range(i+1)), 'reconstruction')

def parse(c):
    den=c['den']
    need(type(den) is int and den==10**10, 'scale')
    vals=c['multipliers']
    need(len(vals)==3 and all(type(x) is int and x>=0 for x in vals),'sign')
    l=[F(x,den) for x in vals]
    keys=[(k,r) for k in ROOTS for r in ROOTS[k]]
    need(len(c['matrices'])==len(keys)==19,'count')
    table=dict(zip(keys,c['matrices']))
    for (k,_), M in table.items():
        positive(M,DIM[k])
    return den,l,table

def budget(l):
    T=F('.262')
    need(F(3,4)*(1-T)**2+F(1,4)==F('.658483')<TARGET and 10+3<=16,'large')
    for P,Q,H in PARAMS:
        need(0<=P<=1 and Q>=0 and H>0 and
             all(4*H*(2*t+P*(1-t))>=t for t in (0,T)), 'square')
    need(18*T*T<F('1.24'), 'moment error')
    cost=2*l[0]+F('1.24')*(l[1]+l[2])
    need(10+cost/2<=16,'linear budget')
    return cost

def adjacency(mask):
    a=[[0]*6 for _ in range(6)]
    for pair, bit in BITS.items():
        i,j=pair
        a[i][j]=a[j][i]=int(bool(mask & bit))
    return a

def index(a,k,start):
    block=range(start,start+WIDTH[k])
    edges=sum(a[i][j] for i,j in combinations(block,2))
    codes=sorted(sum(a[i][j]<<j for j in range(k)) for i in block)
    if k==0:
        return edges
    if k==1:
        return sum(codes)+3*edges
    if k==2:
        u,v=codes
        return (v*(v+1))//2+u+10*edges
    return codes[0]

def score(a,den,l,table):
    raw=den*a[0][1]
    for k in ROOTS:
        root=sum(a[i][j]<<b for b,(i,j) in enumerate(combinations(range(k),2)))
        M=table.get((k,root))
        if M is not None:
            raw+=M[index(a,k,k)][index(a,k,k+WIDTH[k])]
    out=F(raw,den)
    if not all(a[i][j] for i,j in combinations(range(3),2)):
        return out
    def flags(i):
        missing={j for j in range(3) if not a[i][j]}
        low=len(missing)>=2
        return (missing=={0},missing=={1},low and 0 in missing,
                low and 1 in missing,not missing,low)
    A,_,U,_,T3,_=flags(3)
    _,B,_,V,T4,L4=flags(4)
    A5,B5,U5,V5,T5,L5=flags(5)
    D0=(A5+B5)*(4*A*B*(1-a[3][4])-A*B+U*B+A*V)
    D0+=U*V*(F(U5+V5,4)-A5-B5)
    out+=l[0]*D0
    for weight,(P,Q,H) in zip(l[1:],PARAMS):
        def ell(T,L):
            return (4-P)*T-(1-P)-Q*L
        value=T5*(1-a[3][4])-2*T4*T5-P*T4*a[3][5]*(1-a[4][5])
        value+=Q*T5*L4*(1-a[3][4])+H*ell(T4,L4)*ell(T5,L5)
        out+=weight*6*T3*value
    return out

def census(inputs):
    # Sort vertices by degree, then minimize edge code across tied orders.
    # Cache canonical forms by assigning them to each member of the orbit.
    names={}
    groups=defaultdict(list)
    for m in range(1<<15):
        if any(m&f==f for f in FIVES):
            continue
        a=adjacency(m)
        if m not in names:
            deg=list(map(sum,a))
            sorted_deg=sorted(deg)
            orbit=set()
            canonical=1<<15
            for order in permutations(range(6)):
                code=sum(a[order[i]][order[j]]<<b for b,(i,j) in enumerate(PAIRS))
                orbit.add(code)
                if [deg[i] for i in order]==sorted_deg:
                    canonical=min(canonical,code)
            need(canonical in orbit and 720%len(orbit)==0,'orbit')
            for code in orbit:
                need(code not in names, 'overlap')
                names[code]=canonical
        groups[names[m]].append((m,score(a,*inputs)))
    need(len(groups)==150 and len(names)==sum(map(len,groups.values()))==32596,'census')
    return {min(m for m,_ in rows):sum(s for _,s in rows)/len(rows)
            for rows in groups.values()}

def ceiling(v):
    need(v<=TARGET, 'score ceiling')

def run():
    c=json.loads(Path(__file__).with_name('certificate.json').read_text('ascii'))
    inputs=parse(c)
    cost=budget(inputs[1])
    need(inputs[1]==list(map(F,['.4934712133','7.6176493100','.6955620288'])),'weights')
    need(cost==F('11.295324486712'),'cost')
    scores=census(inputs)
    for v in scores.values():
        ceiling(v)
    need([m for m,v in scores.items() if v==TARGET]==[31],'attainment')
    print('B: 19 positive definite matrices, 32596 labeled graphs, 150 classes')
    print('B: ordered maximum',TARGET,'at representative 31, linear cost',cost)
    print('B: leading coefficient',TARGET/2,'with additive 16n')
    for why in ('pivot','symmetry','sign','linear budget','score ceiling'):
        bad=deepcopy(c)
        if why=='pivot':
            bad['matrices'][0][0][0]=-1
        if why=='symmetry':
            bad['matrices'][1][1][0]+=1
        if why=='sign':
            bad['multipliers'][0]=-1
        if why=='linear budget':
            bad['multipliers'][2]+=10**10
        if why=='score ceiling':
            bad['matrices'][-1][0][0]+=10**10
        try:
            altered=parse(bad)
            budget(altered[1])
            # The empty graph is its own orbit.
            ceiling(score(adjacency(0),*altered))
        except ValueError as exc:
            if str(exc)!=why:
                raise
        else:
            raise RuntimeError('mutation survived: '+why)
    print('B: five negative controls rejected for their specified reasons')
    return scores

if __name__=='__main__':
    run()
