import time,subprocess
start=time.monotonic()
def setkey(key,d):
    subprocess.run(['xdotool','keydown',key],check=True)
    print(round(time.monotonic()-start,3),key,'down',flush=True)
    time.sleep(d)
    subprocess.run(['xdotool','keyup',key],check=True)
    print(round(time.monotonic()-start,3),key,'up',flush=True)
def reset():
    setkey('F2',.2)
def safe():
    reset();setkey('Down',.55);setkey('Up',2.7)
def risk():
    reset();setkey('Down',3.2)
safe();risk()
# Keep down across multiple laps; gate phase varies naturally.
setkey('Down',40)
# Deliberate safe and late/incorrect branches.
setkey('Up',12)
safe();setkey('Down',42)
while time.monotonic()-start<123:
    setkey('Up',2);setkey('Down',3)
