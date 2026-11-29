import json
from math import comb, gcd


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def totient(modulus):
    return sum(gcd(candidate, modulus) == 1 for candidate in range(1, modulus + 1))


def entringer_euler(maximum):
    previous = [1]
    values = [1]
    for index in range(1, maximum + 1):
        current = [0]
        for offset in range(1, index + 1):
            current.append(current[-1] + previous[-offset])
        values.append(current[-1])
        previous = current
    return values


def recurrence_euler(maximum):
    values = [1, 1]
    for index in range(maximum - 1):
        values.append(sum(comb(index, position) * values[position] * values[index + 1 - position] for position in range(index + 1)))
    return values


def integral_signed(branch, maximum):
    values = [1]
    for index in range(1, maximum + 1):
        values.append(branch ** index - sum(comb(index, position) * 2 ** (index - position - 1) * values[position] for position in range(index)))
    return values


def signed_from_euler(branch, index, values):
    if index == 0:
        return 1
    if branch == 1:
        return (-1) ** (index // 2) * values[index] if index % 2 == 0 else 0
    return (-1) ** ((index + 1) // 2) * values[index] if index % 2 else 0


def main():
    totients = {modulus: totient(modulus) for modulus in range(2, 257)}
    maximum = max(120 + 4 * period for period in totients.values())
    values = entringer_euler(maximum)
    require(values[:11] == [1, 1, 1, 2, 5, 16, 61, 272, 1385, 7936, 50521], "Euler normalization")
    require(values[:121] == recurrence_euler(120), "Differential recurrence comparison")
    signed = {branch: integral_signed(branch, 64) for branch in (0, 1)}
    for branch in (0, 1):
        for index in range(65):
            require(signed[branch][index] == signed_from_euler(branch, index, values), "Signed coefficient correspondence")

    propagation_count = 0
    nonzero_shift_count = 0
    odd_equivalence_count = 0
    for modulus, period in totients.items():
        if modulus <= 2:
            continue
        for index in range(121):
            if modulus % 2 and index > 0:
                for multiplier in range(5):
                    require((values[index] % modulus == 0) == (values[index + multiplier * period] % modulus == 0), "Odd-modulus equivalence")
                    odd_equivalence_count += 1
            if values[index] % modulus:
                continue
            for multiplier in range(5):
                require(values[index + multiplier * period] % modulus == 0, "Divisor propagation")
                propagation_count += 1
                nonzero_shift_count += multiplier > 0

    corrected_count = 0
    transferred_count = 0
    prime_powers = [(prime, exponent, prime ** exponent) for prime in (3, 5, 7) for exponent in (1, 2, 3)]
    prime_powers += [(11, exponent, 11 ** exponent) for exponent in (1, 2)]
    for prime, exponent, modulus in prime_powers:
        period = totient(modulus)
        for branch in (0, 1):
            epsilon = (-1) ** (branch * ((prime - 1) // 2))
            for index in range(33):
                retained = sum((-1) ** frequency * pow(2 * frequency + branch, index, modulus) for frequency in range(modulus) if (2 * frequency + branch) % prime) % modulus
                corrected = ((1 - epsilon * pow(prime, index, modulus)) * signed[branch][index]) % modulus
                require(retained == corrected, "Corrected finite sum")
                corrected_count += 1
                if index == 0 or signed[branch][index] % modulus:
                    continue
                for multiplier in range(4):
                    target = index + multiplier * period
                    require(signed_from_euler(branch, target, values) % modulus == 0, "Signed zero transfer")
                    transferred_count += 1

    two_primary_count = 0
    for index in range(maximum + 1):
        if index % 2 == 0:
            require(values[index] % 2 == 1, "Even-index parity")
        else:
            require(values[index] % (1 << (index // 2)) == 0, "Tangent divisibility")
        two_primary_count += 1

    particular_count = 0
    for index in range(8):
        if index == 3:
            continue
        period = totient(values[index])
        for multiplier in range(5):
            target = index + multiplier * period
            require(target <= maximum, "Particular target range")
            require(values[target] % values[index] == 0, "Particular family")
            particular_count += 1
    for multiplier in range(61):
        require((values[3 + multiplier] % 2 == 0) == (multiplier % 2 == 0), "Excluded-index characterization")
    require(values[1] % 3 != values[3] % 3, "Nonzero-residue comparison")
    require(values[3] % 8 != 0 and values[7] % 8 == 0, "Even-modulus converse comparison")
    print(json.dumps({
        "status": "pass",
        "arithmetic": "exact integers",
        "euler_generation": {"method": "Entringer triangle", "indices": [0, maximum]},
        "differential_recurrence_comparison": {"indices": [0, 120], "equal": True},
        "signed_recurrence_comparison": {"branches": [0, 1], "indices": [0, 64], "equal": True},
        "divisor_propagation": {"starting_indices": [0, 120], "moduli": [3, 256], "multipliers": [0, 4], "instances_with_divisibility_premise": propagation_count, "positive_shift_instances": nonzero_shift_count},
        "odd_modulus_equivalence": {"starting_indices": [1, 120], "odd_moduli": [3, 255], "multipliers": [0, 4], "instances": odd_equivalence_count},
        "corrected_sum": {"prime_powers": [modulus for prime, exponent, modulus in prime_powers], "branches": [0, 1], "indices": [0, 32], "instances": corrected_count},
        "signed_zero_transfer": {"starting_indices": [1, 32], "multipliers": [0, 3], "instances_with_zero_premise": transferred_count},
        "two_primary": {"indices": [0, maximum], "instances": two_primary_count},
        "particular_family": {"starting_indices": [0, 7], "excluded_index": 3, "multipliers": [0, 4], "instances": particular_count},
        "excluded_index_characterization": {"index": 3, "multipliers": [0, 60], "instances": 61},
        "scope": "Finite exact calculations supporting the stated written proofs."
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
