#!/usr/bin/env python3
"""Exact F_2 audit of the minimal six-observation atom reconstruction."""
from itertools import product

# Atom order: (u,v,e,q_A,q_B,q_C)
# Observation order: (a,b,c,U,V,X)
# a=u+v+q_A; b=v+e+q_B; c=u+e+q_C; U=u; V=v; X=u+q_B
R = [
    [1, 1, 0, 1, 0, 0],
    [0, 1, 1, 0, 1, 0],
    [1, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0],
    [1, 0, 0, 0, 1, 0],
]

def obs(w):
    return tuple(sum(x*y for x, y in zip(row, w)) % 2 for row in R)

def recover(y):
    a, b, c, U, V, X = y
    return (U, V, b ^ V ^ X ^ U, a ^ U ^ V, X ^ U, c ^ b ^ V ^ X)

images = set()
for w in product((0, 1), repeat=6):
    y = obs(w)
    images.add(y)
    assert recover(y) == w

assert len(images) == 64
print("PASS: six observations are injective on all 64 atom-parity vectors")
print("PASS: explicit inverse recovers (u,v,e,q_A,q_B,q_C)")
print("PASS: six observations attain the information-theoretic lower bound")
