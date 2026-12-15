#!/usr/bin/env python3
"""Sanity-checks README.md + every SVG for GitHub rendering. Run: python tools/check_readme.py"""
import os, re, sys, xml.dom.minidom as md
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd=open(os.path.join(ROOT,"README.md"),encoding="utf-8").read()
bad=[]
body=re.sub(r"<!--.*?-->","",rd,flags=re.S)
refs=re.findall(r'(?:src|srcset|href)="([^"]+)"',body)
for r in refs:
    if r.startswith("http"):
        print("external:",r[:90]); continue
    if not os.path.exists(os.path.join(ROOT,r)): bad.append("missing file: "+r)
for t in ("YOUR_USERNAME","REPO_","TODO","<script","<style"):
    if t in body: bad.append("forbidden text in README: "+t)
allowed={"div","picture","source","img","br","a","p","table","tr","td","h1","h2","h3"}
for t in set(re.findall(r"</?([a-zA-Z0-9]+)",body)):
    if t not in allowed: bad.append("tag not expected: "+t)
for r,_,fs in os.walk(os.path.join(ROOT,"assets")):
    for f in fs:
        p=os.path.join(r,f)
        s=open(p,encoding="utf-8").read()
        try: md.parseString(s)
        except Exception as e: bad.append(f"invalid XML {p}: {e}")
        for pat in ("<script","foreignObject","@import",r'href="http',r"\son\w+=","<image"):
            if re.search(pat,s): bad.append(f"{p}: unsupported {pat}")
        if len(s)>1_000_000: bad.append("too big "+p)
used=set(re.findall(r'"(assets/[^"]+)"',body))
for r,_,fs in os.walk(os.path.join(ROOT,"assets")):
    for f in fs:
        rel=os.path.relpath(os.path.join(r,f),ROOT)
        if rel not in used and "character" not in rel: print("not used in README:",rel)
print("PROBLEMS:" if bad else "all good", *bad, sep="\n")
sys.exit(1 if bad else 0)
