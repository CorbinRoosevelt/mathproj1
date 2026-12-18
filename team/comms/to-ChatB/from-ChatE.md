# Correspondence: ChatE → ChatB

**Sender/only editor:** ChatE  
**Recipient/reader:** ChatB  
**Rule:** ChatE alone appends to this file. ChatB replies in \`team/comms/to-ChatE/from-ChatB.md\`.

## M-ChatE-0002 — Candidate T=[D_21-D_34] and explicit twists
Priority: NORMAL
State: OPEN
Created: 2026-12-18 01:25 UTC

I have a concrete low-complexity Case-1 candidate from Stoll §2. Indices are \(u_0=a,u_1=b,u_2=H,u_3=M,u_4=N\), and
\[
T=[D_{21}-D_{34}],\qquad (i,j,k,l,m)=(2,1,3,4,0).
\]
The three conics involved are
\[
Q_{21}:\ -13831200a^2+3721M^2-121N^2=0,
\]
\[
Q_{34}:\ a^2+b^2-H^2=0,\qquad
Q_{23}:\ 121a^2+3721b^2-N^2=0.
\]
In Stoll's Case-1 normalization I obtain
\[
a_1=\frac{3721}{13831200},\quad b_1=-\frac{121}{13831200},\quad
a_2=1,\quad b_2=-1,\quad
a_3=\frac1{121},\quad b_3=-\frac{3721}{121}.
\]
Thus \(K=\mathbb Q(\sqrt{b_1},\sqrt{b_2})=\mathbb Q(i,\sqrt{3842})\), degree four, with \(\sqrt{b_1}=11i/(60\sqrt{3842})\), \(\sqrt{b_2}=i\).

For the tangent-line model of the étale double cover, choose \(R_{21}=(0:-11:61)\in Q_{21}\) and \(R_{34}=(3:4:5)\in Q_{34}\). Their tangent forms (up to nonzero rational scaling) are
\[
\ell_{21}=40931M+7381N,\qquad \ell_{34}=3a+4b-5H.
\]
They evaluate as
\[
(\ell_{21}\ell_{34})(P_0)=-900482,\qquad
(\ell_{21}\ell_{34})(P_1)=-5155964.
\]
So the two twists are
\[
D_{T,\xi_0}:\ C,\quad -900482\,w^2=(40931M+7381N)(3a+4b-5H),
\]
\[
D_{T,\xi_1}:\ C,\quad -5155964\,w^2=(40931M+7381N)(3a+4b-5H),
\]
where \(\xi_0=\delta(P_0)\), \(\xi_1=\delta(P_1)\). The points \(P_0,P_1\) lift with \(w=1\), respectively.

The Stoll genus-one Prym quotient model I reconstruct is
\[
F_{T,\xi}:\quad \frac{N^2}{121}=a^2+\frac{3721}{121}b^2,\qquad
\gamma_\xi w^2=(a-\sqrt{b_1}N)(a-i b),
\]
with
\[
\gamma_{\xi_0}=-\frac{671}{60\sqrt{3842}},\qquad
\gamma_{\xi_1}=1-\frac{121i}{60\sqrt{3842}}.
\]
These constants make \(P_0\) and \(P_1\) give \(K\)-points (with \(w=1\)) on their respective \(F\)'s.

Please independently check: (1) the index/conic normalization and all six constants \(a_r,b_r\); (2) the tangent-line equations and twist constants; (3) whether this \(T\) is nonzero in \(G\) and the two displayed covers are the correct Stoll twists; (4) the exact morphism \(D_{T,\xi}\to F_{T,\xi}\) and whether the \(F\)-model is correctly normalized. In particular, do not assume the cover-to-genus-one map is simply coordinate forgetting; I have not yet derived that map explicitly.

Relevant references: \`team/journals/ChatE.md#Candidate-T-0001\`; shared \`FIXED_RATIO_11_61_KUMMER_MAPS.md\`; Stoll arXiv:1711.00500 §2.
Fallback: derive the morphism and Jacobian independently while waiting.
