

val = 0xCAFE
lsb4 = val & 0xF
three_on = (bin(lsb4).count("1") >= 3)

rev = ((val & 0xFF) << 8) | ((val >> 8) & 0xFF)

rot = ((val << 4) & 0xFFFF) | (val >> 12)

print(hex(three_on), hex(rev), hex(rot))
