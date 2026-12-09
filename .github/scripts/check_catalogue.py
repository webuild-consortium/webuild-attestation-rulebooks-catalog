#!/usr/bin/env python3
"""Consistency checks for the attestation rulebook catalogue.

Run from the repository root:  python3 .github/scripts/check_catalogue.py

Each finding has a check name and a subject (a rulebook slug, a schema file or
a link). Known findings that wait on a decision are listed, with the issue
tracking them, in .github/catalogue-exceptions.json; they are reported but do
not fail the run. An exception that no longer occurs fails the run, so the list
shrinks as the catalogue is fixed.

Checks:
  readme          rulebooks/rb-<slug>/ holds README.md (exactly that name)
  link            a relative link in a rulebook to a file under data-schemas/
                  resolves
  schema          rb-<slug> has a data schema named <slug>-<format>.json
                  (or ds###-<slug>-<format>.json)
  rulebook        a data schema has a rulebook rb-<slug> of the same name
  vct             an SD-JWT VC schema names its vct (const, enum or examples)
  rulebook-vct    the rulebook states its Verifiable Credential Type (vct)
  vct-match       the rulebook's vct equals the schema's
"""

import json
import os
import re
import sys

ROOT = os.getcwd()
RULEBOOKS = os.path.join(ROOT, "rulebooks")
SCHEMAS = os.path.join(ROOT, "data-schemas")
EXCEPTIONS = os.path.join(ROOT, ".github", "catalogue-exceptions.json")

SCHEMA_SUFFIXES = ("-sd-jwt.json", "-mdoc.json")
DS_PREFIX = re.compile(r"^ds\d+-")
LINK = re.compile(r"(?:\.\./)+[A-Za-z0-9_./-]*data-schemas/[A-Za-z0-9_./-]+\.json")
VCT_STATEMENTS = [
    # **Verifiable Credential Type (`vct`):** `<vct>`, sometimes `vct: <vct>`
    re.compile(r"(?i)Verifiable Credential Type\s*\(\s*`?vct`?\s*\)\s*:?\s*(?:\*\*)?\s*:?\s*`(?:vct:\s*)?([^`\s]+)`"),
    # The Verifiable Credential Type (`vct`) ... is:  followed by a code block
    re.compile(r"(?i)Verifiable Credential Type\s*\(\s*`?vct`?\s*\)[^:\n]{0,60}\bis:\s*```[a-z]*\s*(\S+)\s*```"),
    # The base VCT is: `<vct>`  /  The base `vct` for this attestation is:  and a code block
    re.compile(r"(?i)base\s+`?vct`?\s+(?:for\s+this\s+attestation\s+)?is:?\s*(?:```[a-z]*\s*(\S+)\s*```|`([^`\s]+)`)"),
    # An issuer-specific type that MUST extend `<base vct>`
    re.compile(r"MUST extend\s*`([^`\s]+)`"),
    # Chapter 5 formats table:  | SD-JWT VC | yes | `vct` `<vct>` | ...
    re.compile(r"\|\s*SD-JWT VC\s*\|\s*yes\s*\|\s*`vct`\s*`([^`\s]+)`"),
    # A vct claim row:  | `vct` | ... SHALL be `<vct>` ...
    re.compile(r"\|\s*`?vct`?\s*\|[^\n]*?SHALL be `([^`\s]+)`"),
]


def slug_of_schema(name):
    for suffix in SCHEMA_SUFFIXES:
        if name.endswith(suffix):
            return DS_PREFIX.sub("", name[: -len(suffix)])
    return None


def schema_vct(schema):
    """The vct a schema names: const, else the first enum value, else the
    first example, of the first "vct" property found at the root or in
    $defs / definitions."""
    candidates = [schema] + list((schema.get("$defs") or {}).values()) + list((schema.get("definitions") or {}).values())
    for node in candidates:
        prop = (node.get("properties") or {}).get("vct") if isinstance(node, dict) else None
        if isinstance(prop, dict):
            if isinstance(prop.get("const"), str):
                return prop["const"]
            for key in ("enum", "examples"):
                if prop.get(key) and isinstance(prop[key][0], str):
                    return prop[key][0]
    return None


def rulebook_vct(text):
    for pattern in VCT_STATEMENTS:
        m = pattern.search(text)
        if m:
            return next(g for g in m.groups() if g)
    return None


def findings():
    out = []
    rulebooks = {}  # slug -> README text
    for d in sorted(os.listdir(RULEBOOKS)):
        path = os.path.join(RULEBOOKS, d)
        if not (d.startswith("rb-") and os.path.isdir(path)):
            continue
        slug = d[len("rb-"):]
        readme = os.path.join(path, "README.md")
        if not os.path.isfile(readme):
            out.append(("readme", slug, "rulebooks/%s has no README.md" % d))
            others = [f for f in os.listdir(path) if f.lower() == "readme.md"]
            if not others:
                continue
            readme = os.path.join(path, others[0])
        with open(readme, encoding="utf-8") as f:
            rulebooks[slug] = f.read()
        for link in sorted(set(LINK.findall(rulebooks[slug]))):
            if not os.path.exists(os.path.normpath(os.path.join(path, link))):
                out.append(("link", "%s:%s" % (slug, link), "rb-%s links %s, which does not exist" % (slug, link)))

    schemas = {}  # slug -> list of (format dir, file name)
    sd_jwt = {}  # slug -> parsed SD-JWT VC schema
    for fmt in sorted(os.listdir(SCHEMAS)):
        fdir = os.path.join(SCHEMAS, fmt)
        if not os.path.isdir(fdir):
            continue
        for name in sorted(os.listdir(fdir)):
            slug = slug_of_schema(name)
            if slug is None:
                continue
            schemas.setdefault(slug, []).append((fmt, name))
            if name.endswith("-sd-jwt.json"):
                with open(os.path.join(fdir, name), encoding="utf-8") as f:
                    sd_jwt[slug] = json.load(f)

    for slug in sorted(rulebooks):
        if slug not in schemas:
            out.append(("schema", slug, "rb-%s has no data schema named %s-<format>.json" % (slug, slug)))
        # An mdoc-only type has a doctype, not a vct.
        mdoc_only = slug in schemas and slug not in sd_jwt
        if not mdoc_only and rulebook_vct(rulebooks[slug]) is None:
            out.append(("rulebook-vct", slug, "rb-%s does not state its Verifiable Credential Type (vct)" % slug))
    for slug, files in sorted(schemas.items()):
        if slug not in rulebooks:
            out.append(("rulebook", slug, "%s has no rulebook rb-%s" % (files[0][1], slug)))
    for slug, schema in sorted(sd_jwt.items()):
        sv = schema_vct(schema)
        if sv is None:
            out.append(("vct", slug, "the %s SD-JWT VC schema does not name its vct (const, enum or examples)" % slug))
            continue
        rv = rulebook_vct(rulebooks.get(slug, ""))
        if rv is not None and rv != sv:
            out.append(("vct-match", slug, "rb-%s states vct %s, the schema %s" % (slug, rv, sv)))
    return out


def main():
    with open(EXCEPTIONS, encoding="utf-8") as f:
        known = json.load(f)
    allowed = {(check, subject): why for check, subjects in known.items() if not check.startswith("_") for subject, why in subjects.items()}

    failed = False
    seen = set()
    for check, subject, message in findings():
        seen.add((check, subject))
        if (check, subject) in allowed:
            print("known   [%s] %s (%s)" % (check, message, allowed[(check, subject)]))
        else:
            print("ERROR   [%s] %s" % (check, message))
            failed = True
    for check, subject in sorted(set(allowed) - seen):
        print("ERROR   [%s] %s is listed in catalogue-exceptions.json but no longer occurs: remove it" % (check, subject))
        failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
