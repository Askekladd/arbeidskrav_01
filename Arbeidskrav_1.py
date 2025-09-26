"""
Arbeidskrav_01
Jørgen L. Nyborg
"""

# Lengde kjørt og dager i året
km1 = 10000.0
år = 365.0

# Forsikring
fEl = 5000.0
fBe = 7500.0

# Trafikkforsikringsavgif
tAv = 8.38 * år

# Drivstoffbruk
drivEl = (0.2 * 2) * km1
drivBe = 1.0 * km1

# Bomavgift
bomEl = 0.1 * km1
bomB1 = 0.3 * km1

# Utregning
elP1 = fEl + tAv +  drivEl + bomEl
beP1 = fBe + tAv + drivBe + bomB1

print("Totalkostnader for elbil er", elP1,"kr i året.")
print("Totalkostnader for bensinbil er", beP1,"kr i året.")
