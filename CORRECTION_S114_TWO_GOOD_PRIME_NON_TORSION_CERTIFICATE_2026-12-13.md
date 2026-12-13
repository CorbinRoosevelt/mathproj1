# Correction and replacement non-torsion certificate for the (1,14) point

Date: 2026-12-13

## Point and curve

For
\[
E:Y^2=X(X-197^2)(X-195^2)
\]
the point
\[
Q=(88985,-15084160)
\]
is rational and has Kummer class 65, since \(88985=65\cdot37^2\). Direct substitution verifies the curve equation.

## Correction to the earlier argument

The reduction of Q modulo 23 has order 16. The earlier note incorrectly asserted that Mazur's theorem excludes rational torsion of order divisible by 16. This is false: rational elliptic curves may have a point of order 16. The single-prime argument was therefore insufficient.

## Correct non-torsion proof using two good primes

The discriminant of the cubic model is
\[
\Delta_E=16d^4e^4(d^2-e^2)^2
=16d^4e^4(4a^2b^2)^2
\]
up to the usual sign convention (the displayed expression is the cubic-polynomial discriminant times 16). For (a,b)=(1,14), neither 11 nor 23 divides the discriminant, so both are primes of good reduction.

A direct count gives
\[
\#E(\mathbb F_{11})=8.
\]
Thus the 2-primary subgroup of \(E(\mathbb F_{11})\) has order 8.

Modulo 23, direct finite-field addition gives
\[
\operatorname{ord}(Q\bmod23)=16.
\]
At a prime of good reduction p, reduction is injective on rational torsion of order prime to p. Therefore, if Q were torsion, its 2-primary component would inject into \(E(\mathbb F_{11})\), forcing that component to have order at most 8; but its 2-primary component also injects into \(E(\mathbb F_{23})\), where the reduction of Q has order 16. This is a contradiction.

Hence Q is non-torsion, and
\[
\boxed{\operatorname{rank}E(\mathbb Q)\geq1.}
\]

The finite-field computations are reproducible by counting points and repeated addition in the displayed Weierstrass model. This replaces the invalid one-prime Mazur argument.
