import json
from math import gcd, lcm

import verify


def carmichael(modulus):
    remaining = modulus
    result = 1
    prime = 2
    while prime * prime <= remaining:
        exponent = 0
        while remaining % prime == 0:
            remaining //= prime
            exponent += 1
        if exponent:
            component = 2 ** (exponent - 2) if prime == 2 and exponent >= 3 else prime ** (exponent - 1) * (prime - 1)
            result = lcm(result, component)
        prime += 1
    if remaining > 1:
        result = lcm(result, remaining - 1)
    return result


def main():
    periods = {modulus: carmichael(modulus) for modulus in range(3, 257)}
    maximum = 120 + 4 * max(periods.values())
    values = verify.entringer_euler(maximum)
    propagation_count = 0
    gcd_count = 0
    shorter_count = 0
    unit_count = 0
    for modulus, period in periods.items():
        assert verify.totient(modulus) % period == 0
        for unit in range(1, modulus):
            if gcd(unit, modulus) == 1:
                assert pow(unit, period, modulus) == 1
                unit_count += 1
        for index in range(121):
            for multiplier in range(5):
                target = index + multiplier * period
                if values[index] % modulus == 0:
                    assert values[target] % modulus == 0, (modulus, index, multiplier)
                    propagation_count += 1
                    shorter_count += multiplier > 0 and period < verify.totient(modulus)
                if modulus % 2 and index > 0:
                    assert gcd(values[index], modulus) == gcd(values[target], modulus), (modulus, index, multiplier)
                    gcd_count += 1
    result = {
        "status": "pass",
        "arithmetic": "exact integers",
        "starting_indices": [0, 120],
        "moduli": [3, 256],
        "multipliers": [0, 4],
        "euler_generation_maximum": maximum,
        "propagation_instances": propagation_count,
        "odd_modulus_gcd_instances": gcd_count,
        "unit_exponent_instances": unit_count,
        "positive_shift_instances_with_strictly_shorter_step": shorter_count,
        "example": {"d": 65, "k": 12, "lambda": carmichael(65), "phi": verify.totient(65), "remainders": [values[12] % 65, values[24] % 65]},
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
