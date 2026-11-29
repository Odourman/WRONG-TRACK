import subprocess,time,random
start=time.monotonic()
def cmd(*args):
    subprocess.run(['xdotool',*args],check=True)
def log(s):
    print(round(time.monotonic()-start,3),s,flush=True)
def hold(key,d):
    cmd('keydown',key); log('down '+key)
    time.sleep(d)
    cmd('keyup',key); log('up '+key)
# Reset, then three deliberately distinct input policies.
hold('F2',0.2)
hold('Up',6)
hold('Down',6)
r=random.Random(20261129)
while time.monotonic()-start<23:
    hold(r.choice(['Up','Down','space']),r.uniform(.15,.5))
    time.sleep(.2)
