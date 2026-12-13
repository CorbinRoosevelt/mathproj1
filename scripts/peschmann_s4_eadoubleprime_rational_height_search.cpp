// Exact bounded rational-point search on
//   E: y^2 = x(x-49)(x-529).
//
// Write x=a/c^2 and y=b/c^3 with a,c positive, gcd(a,c)=1.
// Then b^2 = a(a-49c^2)(a-529c^2). The real locus has x in
// (0,49] or [529,infinity); x<0 and 49<x<529 give a negative RHS.
// The three rational 2-torsion x-coordinates 0,49,529 are handled
// separately and are omitted from the non-torsion search.
//
// This is a bounded search only; it is not a rank computation or proof
// that E(Q) has no non-torsion points.

#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>

using i128 = __int128_t;
using u128 = __uint128_t;

static u128 isqrt(u128 n) {
    if (n == 0) return 0;
    u128 x = 1;
    while (x <= n / x) x <<= 1;
    x >>= 1;
    for (;;) {
        const u128 y = (x + n / x) >> 1;
        if (y >= x) return x;
        x = y;
    }
}

int main(int argc, char** argv) {
    const std::uint64_t Amax = argc > 1 ? std::strtoull(argv[1], nullptr, 10) : 1000000ULL;
    const std::uint64_t Cmax = argc > 2 ? std::strtoull(argv[2], nullptr, 10) : 200ULL;
    std::uint64_t tested = 0;
    std::uint64_t hits = 0;

    for (std::uint64_t c = 1; c <= Cmax; ++c) {
        const std::uint64_t c2 = c * c;
        for (std::uint64_t a = 1; a <= Amax; ++a) {
            if (std::gcd(a, c) != 1) continue;
            if (a == 49 * c2 || a == 529 * c2) continue;

            const i128 aa = static_cast<i128>(a);
            const i128 d1 = aa - static_cast<i128>(49) * c2;
            const i128 d2 = aa - static_cast<i128>(529) * c2;
            const i128 product = aa * d1 * d2;
            if (product <= 0) continue;
            ++tested;

            const u128 n = static_cast<u128>(product);
            const u128 b = isqrt(n);
            if (b * b == n) {
                ++hits;
                std::cout << "POINT a=" << a << " c=" << c << " b="
                          << static_cast<std::uint64_t>(b)
                          << "  x=" << a << "/" << c2
                          << "  y=" << static_cast<std::uint64_t>(b) << "/" << (c2 * c)
                          << "\n";
            }
        }
    }

    std::cout << "tested_positive_primitive_pairs=" << tested << "\n"
              << "non_torsion_hits=" << hits << "\n"
              << "numerator_bound=" << Amax << "\n"
              << "denominator_bound=" << Cmax << "\n";
    return 0;
}
