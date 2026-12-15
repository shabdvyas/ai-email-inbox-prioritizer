"""AI Email Inbox Prioritizer - urgency scoring and sorting."""
import re
URGENT={"urgent":30,"asap":30,"deadline":25,"invoice":20,"payment":20,
        "interview":25,"offer":20,"meeting":15,"tomorrow":15,"action required":30}
IMPORTANT_SENDERS={"hr@":25,"ceo@":30,"admissions@":25,"bank":15}
def score(email):
    text=(email["subject"]+" "+email["body"]).lower(); s=0; reasons=[]
    for word,pts in URGENT.items():
        if word in text: s+=pts; reasons.append(word)
    for sender,pts in IMPORTANT_SENDERS.items():
        if sender in email["from"].lower(): s+=pts; reasons.append("important sender")
    if re.search(r"\b\d{1,2} (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b",text):
        s+=10; reasons.append("date mentioned")
    return s,reasons
def label(s):
    return "P1-Do now" if s>=50 else "P2-Today" if s>=25 else "P3-Later"

INBOX=[
 {"from":"hr@company.com","subject":"Interview tomorrow - action required","body":"Please confirm by 15 dec"},
 {"from":"newsletter@news.com","subject":"Your weekly digest","body":"Top stories this week"},
 {"from":"admissions@school.edu","subject":"Application deadline reminder","body":"Submit before deadline"},
 {"from":"friend@mail.com","subject":"Weekend plan?","body":"Movie on sunday?"},
 {"from":"billing@bank.com","subject":"Invoice payment due","body":"Payment overdue"},
]
if __name__=="__main__":
    ranked=sorted(INBOX,key=lambda e:score(e)[0],reverse=True)
    for e in ranked:
        s,r=score(e)
        print(f"[{label(s)}] score={s:>3}  {e['subject']}  <- {e['from']}  ({', '.join(r) or 'no signals'})")
