#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>

using i128 = __int128_t;

static i128 isqrt128(i128 x) {
    if (x <= 0) return 0;
    const long double approximation = std::sqrt(static_cast<long double>(x));
    unsigned long long n = static_cast<unsigned long long>(approximation);
    while (static_cast<i128>(n) * n > x) --n;
    while (static_cast<i128>(n + 1) * (n + 1) <= x) ++n;
    return static_cast<i128>(n);
}

int main(int argc, char** argv) {
    const int bound = argc > 1 ? std::atoi(argv[1]) : 50000;
    unsigned long long tested = 0;
    unsigned long long hits = 0;

    // Necessary conditions proved in the accompanying note:
    // a,b positive odd; gcd(a,b)=1; gcd(ab,15)=1; and
    // s^2 = 72 a^4 + 289 a^2 b^2 + 200 b^4.
    for (int a = 1; a <= bound; a += 2) {
        if (a % 3 == 0 || a % 5 == 0) continue;
        const i128 a2 = static_cast<i128>(a) * a;
        const i128 a4 = a2 * a2;
        for (int b = 1; b <= bound; b += 2) {
            if (b % 3 == 0 || b % 5 == 0 || std::gcd(a, b) != 1) continue;
            ++tested;
            const i128 b2 = static_cast<i128>(b) * b;
            const i128 b4 = b2 * b2;
            const i128 value = 72 * a4 + 289 * a2 * b2 + 200 * b4;
            const i128 s = isqrt128(value);
            if (s * s == value) {
                ++hits;
                std::cout << "point: a=" << a << " b=" << b << " s="
                          << static_cast<unsigned long long>(s) << '\n';
            }
        }
    }
    std::cout << "bound=" << bound << " tested_pairs=" << tested
              << " hits=" << hits << '\n';
    std::cout << "A zero count is a bounded search, not a proof of insolubility.\n";
    return 0;
}
