#!/usr/bin/env bash
set -euxo pipefail
mkdir -p out/B5 out/B6 out/B4
echo 'cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291  tools/dasm' | sha256sum -c
for V in B5 B6 B4; do
  BASE="$V"; if [ "$V" = B6 ]; then BASE=B5; fi
  d=$(mktemp -d)
  python3 research/global_optimization/generate.py G2 "$d"
  python3 research/architectural_closure/patch.py G2KLA "$d"
  python3 research/final_convergence/integrate.py B1 "$d"
  (cd "$d"; patch -p0 < "$GITHUB_WORKSPACE/research/final_convergence/$BASE.patch")
  if [ "$V" = B6 ]; then python3 health/b6/patch_b5.py "$d"; fi
  cp "$d"/{game.asm,tables.inc,graphs.json} production/
  cp production/game.asm src/main.asm
  python3 tools/build_romdev_v.py "$PWD/tools/dasm" | tee "out/$V/build.log"
  cp production/romdev_v/build/WRONG_TRACK_ROMDEV_V_NTSC.bin "out/$V/rom.bin"
  cp production/romdev_v/build/bank*.sym "out/$V/"
  cp production/romdev_v/build/bank*.lst "out/$V/"
  cp production/{game.asm,tables.inc,graphs.json} "out/$V/"
  test "$(wc -c < "out/$V/rom.bin")" = 16384
  case "$V" in
    B5) H=781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48;;
    B6) H=a548239d687cd189f0b08a384832d975e1a845a432297e4b81ac5470f28fd169; cmp "out/$V/rom.bin" health/b6/WRONG_TRACK_B6_NTSC_F6.bin;;
    B4) H=dd00404a4385de85387361a57bd1856c7b9fd98a3ff09e017cb0cdcd3ad0950f;;
  esac
  echo "$H  out/$V/rom.bin" | sha256sum -c
done
cmp out/B5/graphs.json out/B6/graphs.json
git clone --depth 1 --branch v0.55.0 https://github.com/JetSetIlly/Gopher2600.git /tmp/gopher-src
test "$(git -C /tmp/gopher-src rev-parse HEAD)" = 184aea439dee407b67d3889501259b09d1a2731f
git -C /tmp/gopher-src rev-parse HEAD > out/gopher-source.txt
mkdir -p /tmp/gopher-src/cmd/pvprobe /tmp/gopher-src/cmd/pvfixtures
  python3 verification/presentation_ap3/augment_probe.py lab/graphics_math_20261207/probe.go /tmp/gopher-src/cmd/pvprobe/main.go
  if true; then
    python3 - /tmp/gopher-src/cmd/pvprobe/main.go <<'PY'
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text()
a=";if os.Getenv(\"WT_AP\")==\"2\"{shape=[]int"
b=";if s.Anim<12{shape=[]int{0x00,0x24,0x18,0x24,0x00}};if s.Anim<5{col=0x06}" + a
assert s.count(a)==1
p.write_text(s.replace(a,b))
PY
  fi
  python3 - /tmp/gopher-src/cmd/pvprobe/main.go <<'PY'
import sys,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text()
assert s.count("prev.Delivered==2")==1 and s.count("prev.Delivered!=2")==1
s=s.replace("prev.Delivered==2","q4Advance(prev)").replace("prev.Delivered!=2","!q4Advance(prev)")
s+="\nfunc q4Advance(s State) bool { if s.Level < 1 || s.Level > 9 {return false}; if s.Phase != 7 || s.Cargo == 0 || (s.Dest != 0x5d && s.Dest != 0x8e) {return false}; credit:=1; if s.Level>=3 {credit=s.Cargo}; return s.Delivered+credit >= []int{0,3,3,3,4,4,5,5,6,6}[s.Level] }\n"
a="level=font[s.Level][row]<<5"
b="level=(font[s.Level][row]<<5)|(font[[]int{0,3,3,3,4,4,5,5,6,6}[s.Level]-s.Delivered][row]<<1)"
assert s.count(a)==1
s=s.replace(a,b)
a="objs=append(objs,Obj{x,y,color,v.P.SpriteM[s.Bank&3],1,name,1})"
b="shape:=v.P.SpriteM[s.Bank&3];if i==3 {shape=[]int{0x3c,0x3c}};objs=append(objs,Obj{x,y,color,shape,1,name,1})"
assert s.count(a)==1
s=s.replace(a,b)
p.write_text(s)
PY
  python3 verification/b5_independent/add_reset_probe.py /tmp/gopher-src/cmd/pvprobe/main.go
python3 health/b6/recovery/augment.py /tmp/gopher-src/cmd/pvprobe/main.go
cp /tmp/gopher-src/cmd/pvprobe/main.go out/instrument.go.txt
cp verification/b5_independent/fixtures.go /tmp/gopher-src/cmd/pvfixtures/main.go
# Reuse installed runner dependencies; no ffmpeg installation or unbounded apt.
# Headless observer only. Preserve the CGO build mode where possible.
cd /tmp/gopher-src
if ! go build -o "$GITHUB_WORKSPACE/out/pvprobe" ./cmd/pvprobe >"$GITHUB_WORKSPACE/out/go-first.log" 2>&1; then
  cat "$GITHUB_WORKSPACE/out/go-first.log"
  if grep -qiE 'pkg-config|SDL2|gl\.h|Package gl|cannot find -l' "$GITHUB_WORKSPACE/out/go-first.log"; then
    timeout 180 sudo apt-get -o Acquire::Retries=0 -o Acquire::http::Timeout=15 update -qq
    timeout 180 sudo apt-get -o Acquire::Retries=0 -o Acquire::http::Timeout=15 install -y --no-install-recommends pkg-config libgl1-mesa-dev libsdl2-dev
    go build -o "$GITHUB_WORKSPACE/out/pvprobe" ./cmd/pvprobe
  else exit 1; fi
fi
go build -o "$GITHUB_WORKSPACE/out/pvfixtures" ./cmd/pvfixtures
go version -m "$GITHUB_WORKSPACE/out/pvprobe" > "$GITHUB_WORKSPACE/out/go-build-info.txt"
cd "$GITHUB_WORKSPACE"
( cd out; find . -type f ! -name SHA256SUMS.txt -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS.txt )
