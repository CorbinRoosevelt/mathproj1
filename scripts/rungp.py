# Evaluate a GP script through cypari2 (no gp binary in this environment).
# Mimics gp: comments (\\ ...) stripped; a newline at brace depth 0 ends a statement.
import sys, re, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
buf, depth = [], 0
for line in open(sys.argv[1]).read().splitlines():
    line = re.sub(r"\\\\.*$", "", line)
    buf.append(line); depth += line.count("{") - line.count("}")
    if depth == 0 and "".join(buf).strip():
        s = " ".join(buf).strip()
        s = s[1:-1] if s.startswith("{") and s.endswith("}") and s.count("{") == 1 else s
        pari(s); buf = []
