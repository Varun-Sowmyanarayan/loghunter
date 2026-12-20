#LogHunter
This is a mini project that is done using python and bash, that primarily hunts through a web server log for the signature of NemesIIS (CVE-2026-142748) exploit attempts: unusually long request URLs.
Everything here is just fake and local. The log is just made up text, with no real server, no network and no exploit code.

##why this exists
NemesIIS is a critical flaw in class ASP.NET on Microsoft IIS that was exploited within hours of its december 2026 patch. After an incident like this, the first question is "were we attacked? " Web servers log every single request, so the answer is hiding in the logs. LogHunter is a minimal version of that hunt.

## what it does
1. make_log.py basically creates a fake access.log with 46 requests where 40 of them are normal visits while 6 of them are suspicious ones, with very long URLs (just harmless dots and slashes)
2. hunt.py is a file that reads the log and flags any URL longer than the threshold 256 characters.
3. It prints a report: requests checked, suspicious count, attacker IPs ranked by activity and a verdict.
4. run.sh runs both scripts and deletes the fake log afterwards, so nothing is left behind.

#requirements
python3
a mac or linux terminal with bash

##how to run
for bash it is:
bash run.sh

##what i learned
how a server log records each request, and how to parse it in python
how to turn one known attack signal into a simple detection rule
how a bash script can chain steps together and clean up after itself
