def decode_float(value):
    sign = (value >> 7) & 1
    exp = ((value >> 4) & 7) - 4
    mant = value & 15
    return sign, exp, mant


def encode_float(sign, exp, mant):
    if mant == 0:
        return 0
    if exp < -4:
        return 0
    if exp > 3:
        raise OverflowError("FLOAT OVERFLOW")

    exp_bits = (exp + 4) << 4
    sign_bit = sign << 7
    mant_bits = mant & 15
    result = sign_bit | exp_bits | mant_bits
    return result


def add_float(val1, val2):
    if val1 == 0:
        return val2
    if val2 == 0:
        return val1

    sign1, exp1, mant1 = decode_float(val1)
    sign2, exp2, mant2 = decode_float(val2)

    if exp1 > exp2:
        diff = exp1 - exp2
        mant2 = mant2 >> diff
        new_exp = exp1
    elif exp2 > exp1:
        diff = exp2 - exp1
        mant1 = mant1 >> diff
        new_exp = exp2
    else:
        new_exp = exp1

    if sign1 == sign2:
        result_mant = mant1 + mant2
        result_sign = sign1
    else:
        if mant1 >= mant2:
            result_mant = mant1 - mant2
            result_sign = sign1
        else:
            result_mant = mant2 - mant1
            result_sign = sign2

    if result_mant == 0:
        return 0

    while result_mant >= 16:
        result_mant = result_mant >> 1
        new_exp = new_exp + 1

    while result_mant < 8:
        result_mant = result_mant << 1
        new_exp = new_exp - 1

    final_val = encode_float(result_sign, new_exp, result_mant)
    return final_val


def float_to_decimal(value):
    if value == 0:
        return 0.0
    sign, exp, mant = decode_float(value)
    number = (mant / 16.0) * (2 ** exp)
    if sign == 1:
        number = -number
    return number