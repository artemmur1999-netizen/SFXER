from get import res
import subprocess as sub
import os

def m():
    p = res("settings.txt")
    with open(p, "r") as file:
        d = file.read()
    return d.strip()

mainfile = res(m())
d = os.path.dirname(mainfile)
os.chdir(d)

proc = sub.Popen([mainfile])
extc = proc.wait()

exit(extc)