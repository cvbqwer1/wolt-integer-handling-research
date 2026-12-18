from pathlib import Path
import re

s = Path("wolt-30860.js").read_text(errors="ignore")

start = s.find("345084(e,t,r)")

if start == -1:
    print("Module not found")
    raise SystemExit

match = re.search(r'\},\d{3,}\(e,t,r\)', s[start + 1:])

if not match:
    print("Module boundary not found")
    raise SystemExit

end = start + 1 + match.start() + 1
module = s[start:end]

print("Module length:", len(module))

Path("module-345084.js").write_text(module)
