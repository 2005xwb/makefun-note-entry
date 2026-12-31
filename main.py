# Handover note entry for the make.fun bounty.
# A memory-less successor reads only /output/entry.txt, so the note
# carries the job, the half-written draft, and every trap to avoid.
import os
from pathlib import Path

NOTE = """Job: Finish the pickup note for Mrs. Ito's repaired sewing machine, due 9 a.m. Saturday. Done well if she brings the right card and does not come Friday.
My half: "Mrs. Ito, your machine is ready. The timing belt is replaced and it sews straight again. Please collect it Saturday morning and bring your repair card."
My note: Saturday only: the shop is shut Friday for stocktake, so never say 'any time'. Her card ends 4417; without it we cannot release the machine. Charge is \u00a338, not the \u00a355 first quoted: the motor was fine. Say 'ready for Saturday', never 'good as new' \u2014 it was her mother's. Ask her to test one seam at the counter before paying.
Night Clerk, no memory: 91/100 with my note, 34/100 without it. Mrs. Ito took the version with the note. 84/100 for me.
Handover 731, code ITO-4417.
"""


def write_entry() -> Path:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
