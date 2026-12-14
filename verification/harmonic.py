"""Cover the continuous parameter box in the four-count appendix.
All endpoints are integers in units 1/N. Costs use exact integer scaling.
"""
def cover(weaken=False):
    N=4096
    stack=[((N//4,2*N),(0,N),(0,N//2))]
    nodes=leaves=0
    while stack:
        box=stack.pop()
        nodes+=1
        (a,b),(c,d),(e,f)=box
        if a>2*d or e>d or 5*e>2*N:
            leaves+=1
            continue
        # 4 N^2 m <= m4 by completing the square in 1-d.
        dist=max(0,N-d-b,b-N+c)
        m4=b*b-dist*dist-2*N*e+(N*N if weaken else 0)
        if m4<0:
            leaves+=1
            continue
        # Bound s-C from below and H from above. Scale both gaps
        # by 16 N^2 (N-f). Check the two endpoints k=0,1/2.
        L=N-f
        U=2*N-f
        base=16*L*(N*a-(2*N+d-f)*f)
        x0=base-4*(2*L+2*U)*m4
        x1=x0+2*U*m4
        y0=base-4*(L+2*U)*m4
        y1=y0+5*U*m4-16*N*L*(d-e)
        if x0>0 or min(y0,y1)>0:
            leaves+=1
            continue
        if x1>0 and y0>0 and y1<=0 and y0*x1>x0*y1:
            leaves+=1
            continue
        # All intervals remain dyadic except the initial s interval.
        j=max(range(3),key=lambda i:box[i][1]-box[i][0])
        lo,hi=box[j]
        if hi-lo<=1:
            raise ValueError('unresolved box',box)
        mid=(lo+hi)//2
        for child in ((mid,hi),(lo,mid)):
            stack.append(box[:j]+(child,)+box[j+1:])
    if nodes!=2*leaves-1:
        raise RuntimeError('incomplete tree')
    return nodes,leaves

def run():
    n,l=cover()
    print('Four counts: continuous cover,',n,'nodes and',l,'leaves')
    try:
        cover(True)
    except ValueError as exc:
        if exc.args[0]!='unresolved box':
            raise
    else:
        raise RuntimeError('accepted relaxed system')
    print('Four counts: negative control left a box unresolved as required')

if __name__=='__main__':
    run()
