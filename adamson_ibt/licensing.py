"""Offline indicative quotation; never grants or activates a licence."""
import json
from pathlib import Path


def schedule():
    return json.loads(Path(__file__).with_name("pricing.json").read_text(encoding="ascii"))


def quote(*, people, seats, sector="business", deployment="internal",
          purpose="commercial"):
    s = schedule()
    if (type(people) is not int or type(seats) is not int or
            people < 1 or not 1 <= seats <= people):
        raise ValueError("Require 1 <= seats <= organisation people")
    if sector not in s["sector_floor"] and sector not in s["quote_only_sectors"]:
        raise ValueError("Unknown sector")
    if deployment not in s["deployment_minimum"] and deployment not in s["quote_only_deployments"]:
        raise ValueError("Unknown deployment")
    if purpose in ("student", "independent_noncommercial_research"):
        if people != 1 or seats != 1 or sector != "business" or deployment != "internal":
            raise ValueError("Free use is individual non-institutional use only")
        return dict(status="FREE_IF_ELIGIBLE", currency="AUD", annual_fee=0,
                    licence_granted=False, term_months=None)
    if purpose != "commercial":
        raise ValueError("Unknown purpose")
    if sector in s["quote_only_sectors"] or deployment in s["quote_only_deployments"]:
        return dict(status="NEGOTIATED", currency="AUD", annual_fee=None,
                    licence_granted=False, term_months=12)
    size_rate = next(row["rate"] for row in s["size_rates"]
                     if row["max_people"] is None or people <= row["max_people"])
    rate = max(size_rate, s["sector_floor"][sector])
    minimum = s["deployment_minimum"][deployment]
    return dict(status="INDICATIVE", currency="AUD", rate_per_head=rate,
                seats=seats, seat_fee=seats * rate, deployment_minimum=minimum,
                annual_fee=max(seats * rate, minimum), tax="excluded",
                term_months=12, licence_granted=False)
