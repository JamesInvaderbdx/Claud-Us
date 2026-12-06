"""Outil de diagnostic : affiche la réponse brute des endpoints claude.ai.

Utilise les cookies enregistrés par le widget (~/.claudus_cookie.json).
L'identifiant d'organisation est lu depuis /api/account, comme dans widget.py :
aucun identifiant n'est écrit dans ce fichier.
"""
import json
import os

from curl_cffi import requests as curl

COOKIE_FILE = os.path.expanduser("~/.claudus_cookie.json")


def get(s, url):
    print(f"\n{'=' * 55}\n{url}")
    try:
        r = s.get(url, timeout=15)
        print(f"status: {r.status_code}")
        if r.status_code == 200:
            try:
                print(json.dumps(r.json(), indent=2)[:3000])
            except ValueError:
                print(r.text[:500])
        else:
            print(r.text[:150])
        return r
    except Exception as e:
        print(f"erreur: {e}")
        return None


def main():
    try:
        with open(COOKIE_FILE) as f:
            d = json.load(f)
    except OSError:
        raise SystemExit(f"{COOKIE_FILE} introuvable : lance d'abord le widget pour configurer les cookies.")

    s = curl.Session(impersonate="chrome")
    s.cookies.set("sessionKey",   d["sessionKey"],   domain="claude.ai")
    s.cookies.set("cf_clearance", d["cf_clearance"], domain="claude.ai")

    r = get(s, "https://claude.ai/api/account")
    org_uuid = None
    if r is not None and r.status_code == 200:
        memberships = r.json().get("memberships", [])
        if memberships:
            org_uuid = memberships[0].get("organization", {}).get("uuid")
    if not org_uuid:
        raise SystemExit("Organisation introuvable dans /api/account.")

    base_org = f"https://claude.ai/api/organizations/{org_uuid}"
    for path in [
        f"{base_org}/usage",
        f"{base_org}/rate_limit_status",
        f"{base_org}/limits",
        f"{base_org}/subscription",
        f"{base_org}/entitlements",
    ]:
        get(s, path)


if __name__ == "__main__":
    main()
    input("\nEntrée pour fermer...")
