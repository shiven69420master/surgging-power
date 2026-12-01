n = int(input("Enter a umber (try 64 or 32): "))
is_pow4 = n > 0 and (n &(n - 1)) == 0 and n % 3 == 1
if is_pow4:
    print(" ", n, "  binary:", bin(n)[2:], "  power of 4: yes")
else:
    print(" ", n, "  binary:", bin(n)[2:], "  power of 4: no")

n = int(input("Enter a umber (try 64 or 32): "))
is_pow8 = n > 0 and (n &(n - 1)) == 0 and n % 7 == 1
if is_pow8:
    print(" ", n, "  binary:", bin(n)[2:], "  power of 8: yes")
else:
    print(" ", n, "  binary:", bin(n)[2:], "  power of 8: no")

exp = int(input("Enter exponent (try 3 or 6): "))
print("  exponent", exp, "= binary", bin(exp)[2:])
print("  2^", exp,  "=", 2**exp)