"""Recalculates every worked example and practice answer in the data representation decks."""
from fractions import Fraction as F

def ub(s): return int(s.replace(' ', ''), 2)
def tc(s):
    s = s.replace(' ', ''); n = len(s); v = int(s, 2)
    return v - (1 << n) if s[0] == '1' else v
def tcb(v, n): return format(v & ((1 << n) - 1), f'0{n}b')
def fixed(s, frac):  # unsigned fixed point
    s = s.replace('.', '').replace(' ', ''); return F(int(s, 2), 2 ** frac)
def fixed_tc(s, frac):
    s = s.replace('.', '').replace(' ', ''); return F(tc(s), 2 ** frac)
def mant(s):  # two's complement mantissa with point after first bit
    s = s.replace('.', ''); return F(tc(s), 2 ** (len(s) - 1))
def fp(m, e): return mant(m) * F(2) ** tc(e)

# Deck 1
assert ub('1001101') == 77
assert int('AE', 16) == 174
assert format(156, 'b') == '10011100' and format(156, 'X') == '9C'
assert 9 * 16 + 12 == 156
assert int('3F', 16) == 63 and format(int('3F', 16), '08b') == '00111111'
assert format(int('B7', 16), '08b') == '10110111' and int('B7', 16) == 183
assert 2 ** 30 == 1073741824
assert 2 ** 30 - 10 ** 9 == 73741824
assert format(200, '08b') == '11001000'
assert format(0b11010110, 'X') == 'D6' and 0b11010110 == 214
assert 2 ** 10 == 1024 and 2 ** 20 == 1048576
# Deck 1 questions: 5 bits -> 32 values; 4 KiB = 4096 bytes = 32768 bits
assert 4 * 1024 * 8 == 32768

# Deck 2
assert ub('01101011') == 107 and ub('00110110') == 54
assert format(107 + 54, '08b') == '10100001'
assert 200 + 80 == 280 and format(280, 'b') == '100011000'
assert ub('1011') * ub('110') == 66 and format(66, 'b') == '1000010'
assert tcb(-45, 8) == '11010011' and format(45, '08b') == '00101101'
assert tc('10110110') == -74
assert tcb(-23, 8) == '11101001' and format(50, '08b') == '00110010'
assert format((50 + (-23 & 255)), 'b') == '100011011'  # carry out discarded
assert tc('00011011') == 27
assert format(100, '08b') == '01100100' and format(50, '08b') == '00110010'
assert format(150, '08b') == '10010110' and tc('10010110') == -106
assert tc('10000000') == -128 and tc('01111111') == 127
# Deck 2 questions
assert tcb(-100, 8) == '10011100'
assert tc('11100101') == -27
assert format(77, '08b') == '01001101' and tcb(-29, 8) == '11100011'
assert (77 - 29) == 48 and format(48, '08b') == '00110000'
assert format(ub('01001101') + ub('11100011'), 'b') == '100110000'
assert ub('1101') * ub('101') == 65 and format(65, 'b') == '1000001'
assert ub('0101 1011') + ub('0011 0110') == 145 and format(145, '08b') == '10010001'

# Deck 3
assert fixed('0110.1010', 4) == F(53, 8)  # 6.625
assert fixed('0101.1100', 4) == F(23, 4)  # 5.75
assert fixed_tc('1101.1000', 4) == F(-5, 2)
assert fp('0.1101000', '0011') == F(13, 2)
assert fp('1.0110000', '0010') == F(-5, 2)
assert fp('0.1100000', '1110') == F(3, 16)
assert fp('0.1100010', '0100') == F(49, 4)  # 12.25
assert fp('1.0010000', '0010') == F(-7, 2)
assert fp('0.0010110', '0101') == fp('0.1011000', '0011') == F(11, 2)
assert fp('1.1101000', '0011') == fp('1.0100000', '0001') == F(-3, 2)
# 6.3 nearest in 4.4 fixed point
cands = [F(i, 16) for i in range(256)]
best = min(cands, key=lambda c: abs(c - F(63, 10)))
assert best == F(101, 16)  # 6.3125 = 0110.0101
abs_err = best - F(63, 10)
assert abs_err == F(1, 80)  # 0.0125
rel = abs_err / F(63, 10)
assert round(float(rel) * 100, 3) == 0.198
# 0.1 never exact: 0.1 = 1/10, denominator not power of 2
# range of 8-bit mantissa / 4-bit exponent normalised
maxv = mant('0.1111111') * 2 ** 7
assert maxv == F(127, 1)
minpos = mant('0.1000000') * F(2) ** -8
assert minpos == F(1, 512)
mostneg = mant('1.0000000') * 2 ** 7
assert mostneg == -128
# Deck 3 questions
assert fp('0.1011000', '0010') == F(11, 4)  # 2.75
assert fp('1.0100000', '0011') == F(-6)
assert fp('0.0110100', '0110') == fp('0.1101000', '0101') == F(26)
assert fixed('0011.0110', 4) == F(27, 8)  # 3.375
# 9.5 -> 1001.1 -> 0.1001100 x 2^4
assert fp('0.1001100', '0100') == F(19, 2)
# relative error 1000 vs 1 with abs 0.5
assert F(1, 2) / 1000 == F(1, 2000)

# Deck 4
assert ord('7') == 55 and format(55, '07b') == '0110111'
assert ord('A') == 65 and ord('a') == 97 and ord('0') == 48
assert format(ord('A'), '07b') == '1000001'
assert '1011001'.count('1') == 4  # even parity bit 0
assert '1101011'.count('1') == 5  # even parity bit 1
assert (120 + 200 + 45) % 256 == 109
isbn = '978030640615'
s = sum(int(d) * (1 if i % 2 == 0 else 3) for i, d in enumerate(isbn))
assert (10 - s % 10) % 10 == 7
# Deck 4 questions
assert '0110010'.count('1') == 3  # even parity -> 1
assert ord('B') == 66 and format(66, '07b') == '1000010'
assert (75 + 140 + 230 + 18) % 256 == 207

# Deck 5
bits = 1920 * 1080 * 24
assert bits == 49766400 and bits // 8 == 6220800
assert round(6220800 / 2 ** 20, 2) == 5.93
assert 2 ** 24 == 16777216
# questions
assert 800 * 600 * 8 // 8 == 480000
assert 2 ** 5 == 32
assert 1000 * 500 * 16 // 8 == 1000000

# Deck 6
assert 44100 * 16 * 60 == 42336000 and 42336000 // 8 == 5292000
assert 44100 / 2 == 22050
def caesar(t, k): return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in t)
assert caesar('HELLO', 3) == 'KHOOR' and caesar('KHOOR', -3) == 'HELLO'
assert format(0b01000001 ^ 0b00101101, '08b') == '01101100'
assert format(0b01101100 ^ 0b00101101, '08b') == '01000001'
assert 0b01101100 == 108 and chr(108) == 'l'
# RLE
from itertools import groupby
rle = ''.join(f'{len(list(g))}{k}' for k, g in groupby('AAAABBBCCD'))
assert rle == '4A3B2C1D'
rle2 = ''.join(f'{len(list(g))}{k}' for k, g in groupby('WWWWWWBBBWWWW'))
assert rle2 == '6W3B4W'
# questions
assert 8000 * 8 * 10 // 8 == 80000
assert caesar('COMPUTER', 5) == 'HTRUZYJW'
assert 2 * 20000 == 40000
assert 48000 * 24 * 2 * 30 // 8 == 8640000

print('All worked examples check out.')
assert int('110110', 2) == 54 and 0x36 == 54
assert tc('11111111') == -1 and ub('10110010') == 178
assert 0x5B == 91 and tc('10010001') == -111
rle3 = ''.join(f'{len(list(g))}{k}' for k, g in groupby('BBBBBWWBBBBBBB'))
assert rle3 == '5B2W7B'
assert fp('0.0001000','0000') == F(1,16)
print('Extra checks pass.')
