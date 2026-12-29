from fractions import Fraction as F
D = F
gap = D("0.0016") - D("0.0005") - 2*20*3*4**2*D("1e-9") - 20*5*4**4*D("1e-9") - D("0.000004") - D("0.000001067")
assert gap == D("0.001067413") and gap > D("0.00106")
assert D("2.0000001")*D(".694")**5/120 < D(".0027")
assert 3*189*D("1e-6")/3 + 3*288*D("3e-8") < D("0.0005")
# En M>=10^18, log y>=5e9. Cada término decrece después
# del umbral; exp(-log y/16) < 1e-15 y
# exp(16-log y/(2*log w)) < 1e-15.
outside = D(3,2)*32*840*(D(".0576")/5_000_000_000 + 2*D("1e-15") + 300*D("1e-18"))
assert outside < D("1e-6")
print("Margen:", float(gap), "| cota de M_D lejos:", float(outside))
