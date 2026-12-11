// Exact bounded audit of the E1 normalized-factor residue screen.
// Build: c++ -O3 -std=c++17 e1_fixed_prime_screen.cpp -o e1_fixed_prime_screen
// Run:   ./e1_fixed_prime_screen 500
//
// This is a finite diagnostic, not a proof of a universal obstruction.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

using i128 = __int128_t;
using i64 = std::int64_t;

struct EuclidPair {
    i64 a, b, U, V, W;
};

static bool is_square(i128 value) {
    if (value < 0) return false;
    i64 root = static_cast<i64>(std::sqrt(static_cast<long double>(value)));
    while (static_cast<i128>(root) * root < value) ++root;
    while (static_cast<i128>(root) * root > value) --root;
    return static_cast<i128>(root) * root == value;
}

static int legendre_or_zero(i64 value, int p) {
    value %= p;
    if (value == 0) return 0;
    for (int x = 1; x < p; ++x)
        if ((x * x) % p == value) return 1;
    return -1;
}

int main(int argc, char** argv) {
    const int bound = argc > 1 ? std::atoi(argv[1]) : 100;
    if (bound < 2 || bound > 2000) {
        std::cerr << "Choose 2 <= bound <= 2000 (128-bit audit range).\n";
        return 2;
    }

    const std::vector<int> primes{3, 5, 7, 11, 13, 17, 19, 23, 29};
    std::vector<EuclidPair> pairs;
    for (int a = 2; a <= bound; ++a) {
        for (int b = 1; b < a; ++b) {
            if (std::gcd(a, b) == 1 && ((a - b) & 1)) {
                pairs.push_back({
                    a, b,
                    static_cast<i64>(a) * a - static_cast<i64>(b) * b,
                    2LL * a * b,
                    static_cast<i64>(a) * a + static_cast<i64>(b) * b
                });
            }
        }
    }

    i64 master_hits = 0;
    i64 blocked_by_prefix = 0;
    std::vector<i64> per_prime(primes.size(), 0);
    std::vector<std::vector<std::array<i64, 4>>> first_block(primes.size() + 1);

    for (const auto& x : pairs) {
        for (const auto& y : pairs) {
            const i128 z = static_cast<i128>(x.V) * y.U;
            const i128 w = static_cast<i128>(x.U) * y.V;
            if (!is_square(z * z + w * w)) continue;
            ++master_hits;

            const i64 qB = std::gcd(y.W, x.V);
            const i64 qC = std::gcd(x.W, y.V);
            const i64 H = qB * qC;
            const i64 R0 = (x.W * y.W + x.V * y.V) / H;
            const i64 L0 = (x.W * y.W - x.V * y.V) / H;

            int first = static_cast<int>(primes.size());
            for (int i = 0; i < static_cast<int>(primes.size()); ++i) {
                const int p = primes[i];
                if (legendre_or_zero(R0, p) == -1 ||
                    legendre_or_zero(L0, p) == -1) {
                    ++per_prime[i];
                    if (first == static_cast<int>(primes.size())) first = i;
                }
            }
            first_block[first].push_back({x.a, x.b, y.a, y.b});
        }
    }

    std::cout << "bound=" << bound << "\n";
    std::cout << "primitive opposite-parity Euclid pairs=" << pairs.size() << "\n";
    std::cout << "master-square tuples=" << master_hits << "\n";
    std::cout << "prime set={3,5,7,11,13,17,19,23,29}\n";
    for (int i = 0; i < static_cast<int>(primes.size()); ++i)
        std::cout << "p=" << primes[i] << " blocks=" << per_prime[i] << "\n";

    i64 uncovered = 0;
    for (int i = static_cast<int>(primes.size()); i >= 0; --i)
        uncovered += static_cast<i64>(first_block[i].size());
    std::cout << "uncovered_by_all_nine=" << first_block.back().size() << "\n";
    for (int i = 0; i < static_cast<int>(primes.size()); ++i) {
        if (!first_block[i].empty()) {
            std::cout << "first_block_at_p=" << primes[i]
                      << " count=" << first_block[i].size() << "\n";
        }
    }
    for (const auto& tuple : first_block.back()) {
        std::cout << "uncovered_tuple="
                  << tuple[0] << "," << tuple[1] << ","
                  << tuple[2] << "," << tuple[3] << "\n";
    }
    return uncovered == 0 ? 0 : 1;
}
