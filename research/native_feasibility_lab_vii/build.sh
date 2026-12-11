set -eu
for i in 0 1 2 3; do dasm bank$i.asm -f3 -ob$i.bank -lbank$i.lst -sbank$i.sym; done
cat b?.bank >STATION.bin
test $(stat -c %s STATION.bin) = 16384
sha256sum STATION.bin
