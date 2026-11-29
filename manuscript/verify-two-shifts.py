import json


def valuation(value):
    assert value > 0
    return (value & -value).bit_length() - 1


def euler_numbers(maximum):
    row = [1]
    values = [1]
    for index in range(1, maximum + 1):
        next_row = [0]
        for prior in reversed(row):
            next_row.append(next_row[-1] + prior)
        row = next_row
        values.append(row[index])
    return values


limit = 128
values = euler_numbers(192)
assert values[:8] == [1, 1, 1, 2, 5, 16, 61, 272]
for index, value in enumerate(values):
    expected = index - valuation(index + 1) if index % 2 else 0
    assert valuation(value) == expected

shift_tests = 0
implications = 0
least = {}
for exponent in range(1, limit + 1):
    bound = (exponent + 1).bit_length()
    bound += bound % 2
    holes = [target for target in range(exponent + 1, exponent + 1 + bound)
             if target % 2 and target - valuation(target + 1) < exponent]
    modulus = 1 << exponent
    for shift in range(1, 2 * bound + 1):
        prediction = shift % 2 == 0 and not any(
            target - shift >= exponent + 1
            and target - shift - valuation(target - shift + 1) >= exponent
            for target in holes
        )
        indices = range(len(values) - shift)
        direct = [values[index] % modulus != 0 or values[index + shift] % modulus == 0
                  for index in indices]
        assert all(direct) == prediction, (exponent, shift)
        shift_tests += 1
        implications += len(direct)
        if prediction and exponent not in least:
            least[exponent] = shift

assert least[12] == 4
assert values[13] % (1 << 12) == 0 and values[15] % (1 << 12) != 0
print(json.dumps({
    'euler_indices': [0, 192],
    'valuation_checks': len(values),
    'exponents': [1, limit],
    'shift_range': '1 through 2*H_r for each r',
    'starting_index_range': '0 through 192 minus shift',
    'forward_shift_classifications': shift_tests,
    'direct_divisibility_implications': implications,
    'least_shift_mod_4096': least[12],
}, indent=2))
