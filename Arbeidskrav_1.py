km1 = 10000.0
år = 365.0

fEl = 5000.0
fBe = 7500.0

tAv = 8.38 * år

drivEl = (0.2 * 2) * km1
drivBe = 1.0 * km1

bomEl = 0.1 * km1
bomB1 = 0.3 * km1

elP1 = fEl + tAv +  drivEl + bomEl
beP1 = fBe + tAv + drivBe + bomB1

print("Totalkostnader for elbil er", elP1,"kr i året.")
print("Totalkostnader for bensinbil er", beP1,"kr i året.")
