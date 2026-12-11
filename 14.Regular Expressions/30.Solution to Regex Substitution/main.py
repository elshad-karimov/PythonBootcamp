# Solution to Regex Substitution
import re


def remove_zero(ip):
    output = re.sub(r'\.[0]*', '.', ip)
    return output


print(remove_zero("211.07.095.122"))
print(remove_zero("211.0007.00095.122"))
