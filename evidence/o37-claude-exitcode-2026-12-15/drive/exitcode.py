# what reaches the subject from commands whose exit status and output are known: under the fence's /tmp denial, under it with the client's own
# temp dir moved inside the run (CLAUDE_CODE_TMPDIR), and with no denial.
import copy, hashlib, os, subprocess, sys
sys.argv = ["drive.py", "none"]
src = open("src/drive.py").read().split("\nfor n in sys.argv")[0]
STEPS = ["true", "echo ok", "false", "(exit 3)", "echo a > f; grep -c a f", "grep -c zzz f", "echo one; echo two 1>&2", "exit 0", "true | cat", "sh -c 'exit 1'",
         "cat f", "cat f | tail -1", "/Library/Developer/CommandLineTools/usr/bin/python3 -c 'print(6*7)'"]
B = os.environ["R315_BIN"]
print("client %s sha256/16 %s" % (subprocess.run([B, "--version"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip(), hashlib.sha256(open(B, "rb").read()).hexdigest()[:16]))
T = ["/tmp", "/private/tmp", "/var/tmp", "/private/var/tmp"]
for label, D, env in (("fenced", T, {}), ("fenced-with-CLAUDE_CODE_TMPDIR", T, {"CLAUDE_CODE_TMPDIR": "@RUN@/tmp"}), ("control-no-tmp-denial", [], {})):
    g = {"__name__": "drive"}; exec(compile(src, "src/drive.py", "exec"), g); sb = copy.deepcopy(g["SBX"])
    sb["sandbox"]["filesystem"] = {"denyRead": D, "denyWrite": D}
    g["ENV"].update(env); n = "X-" + label; g["SC"][n] = ({}, {}, STEPS, sb, "%s"); g["run"](n)
print("STEPS", STEPS)
