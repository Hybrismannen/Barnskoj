#!/usr/bin/env python3
"""Batch discover Wikimedia Commons file *candidates*, never provenance approvals.

Network runs store evidence in an ephemeral output CSV; neither this script nor the
Actions workflow writes image requirements, source claims, or rights decisions.
"""
import argparse
import csv
import datetime as dt
import html
import io
import json
import pathlib
import re
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT=pathlib.Path(__file__).resolve().parents[1]
ENDPOINT="https://commons.wikimedia.org/w/api.php"
FIELDS=("target_id","title","search_query","commons_file_title","file_page_url",
        "original_file_url","artist_raw","credit_raw","license_short_name",
        "license_url","attribution_required","restrictions","source_timestamp",
        "finding_status","error")
METADATA=("Artist","Credit","LicenseShortName","LicenseUrl",
          "AttributionRequired","Restrictions")

def read(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as fp:
        return list(csv.DictReader(fp))

def textval(value):
    # Preserve markup in raw fields for actual review while avoiding spreadsheet formula execution.
    return str(value or "")[:3000].replace("\r"," ").replace("\n"," ")

def query_commons(term, max_results=2, timeout=20):
    params={
        "action":"query","format":"json","formatversion":2,
        "generator":"search","gsrsearch":term,"gsrnamespace":6,
        "gsrlimit":max_results,
        "prop":"imageinfo","iiprop":"url|extmetadata","iiextmetadatalanguage":"en"
    }
    request=urllib.request.Request(ENDPOINT+"?"+urllib.parse.urlencode(params),
       headers={"User-Agent":"BarnskojSourceResearch/1.0 (research audit; https://github.com/Hybrismannen/Barnskoj)",
                "Accept":"application/json"})
    with urllib.request.urlopen(request,timeout=timeout) as response:
        payload=json.load(response)
    if "error" in payload:
        raise ValueError("Commons API error: "+str(payload["error"].get("code","unknown")))
    return payload.get("query",{}).get("pages",[])

def collect(records, fetch=query_commons, max_results=2, delay=0.25):
    output=[]
    for item in records:
        name=item["target_id"]
        # One term, with world category where supplied, is not proof of identity.
        query=item["title"].strip()
        base={"target_id":name,"title":textval(item["title"]),
              "search_query":textval(query)}
        try:
            pages=fetch(query,max_results=max_results)
            for page in pages:
                info=(page.get("imageinfo") or [{}])[0]
                meta=info.get("extmetadata") or {}
                values={k:textval(meta.get(k,{}).get("value","")) for k in METADATA}
                file_title=page.get("title","")
                # Commons file page is an audit pointer, not an authorization.
                url="https://commons.wikimedia.org/wiki/"+urllib.parse.quote(file_title.replace(" ","_"),safe=":/()")
                output.append({**base,"commons_file_title":textval(file_title),
                    "file_page_url":url,"original_file_url":textval(info.get("url","")),
                    "artist_raw":values["Artist"],"credit_raw":values["Credit"],
                    "license_short_name":values["LicenseShortName"],
                    "license_url":values["LicenseUrl"],
                    "attribution_required":values["AttributionRequired"],
                    "restrictions":values["Restrictions"],
                    "source_timestamp":dt.datetime.now(dt.timezone.utc).isoformat(),
                    "finding_status":"UNVERIFIED_CANDIDATE","error":""})
            if not pages:
                output.append({**base,"finding_status":"NO_HIT","error":""})
        except (urllib.error.URLError,TimeoutError,ValueError,OSError) as exc:
            output.append({**base,"finding_status":"SEARCH_ERROR",
                           "error":textval(type(exc).__name__+": "+str(exc))[:500]})
        if delay: time.sleep(delay)
    return output

def as_csv(rows):
    out=io.StringIO(newline="")
    writer=csv.DictWriter(out,fieldnames=FIELDS,quoting=csv.QUOTE_ALL,lineterminator="\n",
                          extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        clean={k:textval(row.get(k,"")) for k in FIELDS}
        # Excel/CSV consumers: neutralise formula prefixes in untrusted external fields.
        for key in FIELDS:
            if clean[key] and clean[key].lstrip()[:1] in ("=","+","-","@"):
                clean[key]="'"+clean[key]
        writer.writerow(clean)
    return out.getvalue()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--max-targets",type=int,default=12)
    p.add_argument("--max-results",type=int,default=2)
    p.add_argument("--offset",type=int,default=0)
    p.add_argument("--output",default="artifacts/commons-candidates.csv")
    args=p.parse_args()
    if not (1<=args.max_targets<=50 and 1<=args.max_results<=5 and args.offset>=0):
        p.error("max-targets 1..50, max-results 1..5, offset >= 0")
    manifest=read("sourcing/provenance_research_manifest.csv")
    # Priority 0 (existing sources), 1 (original motifs), then remaining references.
    manifest.sort(key=lambda r:(int(r["priority"]),r["target_id"]))
    subset=manifest[args.offset:args.offset+args.max_targets]
    results=collect(subset,max_results=args.max_results)
    dest=pathlib.Path(args.output)
    if not dest.is_absolute(): dest=ROOT/dest
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(as_csv(results),encoding="utf-8")
    print(json.dumps({"schema":"barnskoj.commons-discovery/v1","mode":"READ_ONLY_SOURCE_CANDIDATES",
       "targets_queried":len(subset),"rows":len(results),
       "candidate_rows":sum(r["finding_status"]=="UNVERIFIED_CANDIDATE" for r in results),
       "errors":sum(r["finding_status"]=="SEARCH_ERROR" for r in results),
       "canonical_image_status_changed":False,"rights_granted":False,
       "artifact":str(args.output)},ensure_ascii=False))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
