// Higher-precision primitive projective local tests for the three remaining
// E_H descent representatives d=5,22,110.
// Build: c++ -O3 -std=c++17 11_61_eh_local_precision.cpp -o eh_local
//
// Every test checks both projective charts modulo p^e. Passing is necessary,
// not sufficient, for a rational point on the corresponding covering.

#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
using i128 = __int128_t;

static bool soluble_mod_pe(i64 d, i64 A, i64 B, int p, int e) {
    i64 q = 1;
    for (int j = 0; j < e; ++j) q *= p;
    vector<unsigned char> squares(q, 0);
    for (i64 n = 0; n < q; ++n)
        squares[(i128)n * n % q] = 1;

    const i64 bd = B / d;

    // V is a unit: scale to (U:V)=(u:1).
    for (i64 u = 0; u < q; ++u) {
        const i64 u2 = (i128)u * u % q;
        const i64 u4 = (i128)u2 * u2 % q;
        i64 rhs = ((i128)(d % q) * u4 +
                   (i128)(A % q) * u2 + bd % q) % q;
        if (rhs < 0) rhs += q;
        if (squares[rhs]) return true;
    }

    // p|V: primitivity forces U to be a unit; scale to (1:p*s).
    for (i64 s = 0; s < q / p; ++s) {
        const i64 v = (i64)p * s;
        const i64 v2 = (i128)v * v % q;
        const i64 v4 = (i128)v2 * v2 % q;
        i64 rhs = ((i128)(d % q) +
                   (i128)(A % q) * v2 +
                   (i128)(bd % q) * v4) % q;
        if (rhs < 0) rhs += q;
        if (squares[rhs]) return true;
    }
    return false;
}

int main() {
    constexpr i64 A = 13816559;
    constexpr i64 B = -202502599200LL;
    const vector<i64> representatives = {5, 22, 110};
    const vector<pair<int,int>> tests = {
        {2,7},{2,8},{2,9},{2,10},{2,11},{2,12},
        {3,7},{3,8},{3,9},{3,10},
        {5,7},{5,8},
        {11,5},{11,6},
        {17,5},{17,6},
        {61,4},{113,4}
    };

    for (const auto& pe : tests) {
        const int p = pe.first, e = pe.second;
        cout << "p=" << p << " e=" << e << ": ";
        for (i64 d : representatives) {
            cout << d << '='
                 << (soluble_mod_pe(d, A, B, p, e) ? "yes" : "NO")
                 << ' ';
        }
        cout << '\n';
    }
    return 0;
}
