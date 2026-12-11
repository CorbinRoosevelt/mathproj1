#!/usr/bin/env python3
"""Finite-group audit for M-93.

Checks that the stabilizer of 111 in GL(3,2) has order 24 and that its
permutation action on the six other nonzero vectors is exactly the S4
edge action under the M-93 character-to-edge labeling. Also checks that
adding 111 pairs opposite edges of the B,E,G,D K4.
"""
from itertools import combinations, permutations, product


def det3_mod2(M):
    a,b,c=M[0]; d,e,f=M[1]; g,h,i=M[2]
    return (a*(e*i+f*h)+b*(d*i+f*g)+c*(d*h+e*g)) % 2


def act(M, v):
    return tuple(sum(M[i][j]*v[j] for j in range(3)) % 2 for i in range(3))


def main():
    star=(1,1,1)
    chars=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
    # Character order matches edges BE, BG, BD, EG, ED, GD.
    edges=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    GL=[]
    for entries in product((0,1), repeat=9):
        M=(entries[0:3],entries[3:6],entries[6:9])
        if det3_mod2(M)==1:
            GL.append(M)
    H=[M for M in GL if act(M,star)==star]
    assert len(GL)==168
    assert len(H)==24

    char_perms=set()
    for M in H:
        image=tuple(chars.index(act(M,x)) for x in chars)
        char_perms.add(image)

    edge_perms=set()
    edge_index={edge:i for i,edge in enumerate(edges)}
    for p in permutations(range(4)):
        image=tuple(edge_index[tuple(sorted((p[a],p[b])))] for a,b in edges)
        edge_perms.add(image)

    assert len(char_perms)==24
    assert char_perms==edge_perms

    opposite_pairs=[]
    for i,x in enumerate(chars):
        y=tuple(x[j]^star[j] for j in range(3))
        k=chars.index(y)
        if i<k:
            opposite_pairs.append((i,k))
    assert opposite_pairs==[(0,5),(1,4),(2,3)]
    assert [(edges[i],edges[j]) for i,j in opposite_pairs]==[
        ((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))
    ]

    print({
        "GL3_2_order":len(GL),
        "stabilizer_order":len(H),
        "induced_permutation_group_order":len(char_perms),
        "equals_K4_edge_action":True,
        "opposite_edge_pairs":opposite_pairs,
        "result":"PASS",
    })


if __name__ == "__main__":
    main()
