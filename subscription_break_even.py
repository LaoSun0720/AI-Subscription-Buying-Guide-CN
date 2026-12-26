#!/usr/bin/env python3
"""Zero-dependency CLI calculator for AI subscription vs API pay-as-you-go break-even
and gift-card / short-warranty risk-adjusted daily cost comparison.
"""
from __future__ import annotations

import argparse
import json


def compare_subscription_paths() -> dict:
    # Illustrative transparent formulas matching AIBuy Guide #01 & #03
    official_cny = round(20.0 * 7.28, 2)
    giftcard_spend = 148.40
    direct_recharge_clean_floor = 107.00
    claude_max_5x_cny = 728.00

    api_weekly_uncached_m = 1.8
    api_weekly_cache_write_m = 1.2
    api_weekly_cache_read_m = 14.0
    api_weekly_output_m = 0.65
    # Official USD per 1M tokens (Sonnet-class reference: $3 in / $15 out / $3.75 cw / $0.30 cr)
    weekly_usd = (
        api_weekly_uncached_m * 3.0
        + api_weekly_cache_write_m * 3.75
        + api_weekly_cache_read_m * 0.30
        + api_weekly_output_m * 15.0
    )
    monthly_api_cny = round(weekly_usd * 4.33 * 7.28, 2)

    return {
        "chatgptPlusMonthlyComparisonCNY": {
            "officialWebAt7_28": official_cny,
            "usGiftCard20USD_sample": giftcard_spend,
            "denoisedThirdPartyDirectRechargeFloor": direct_recharge_clean_floor,
            "warning": "Always verify refund responsibility, region restrictions, and full-30-day vs first-login-only warranty.",
        },
        "claudeCodingBreakEvenSample": {
            "assumedWeeklyTokensM": {
                "uncachedInput": api_weekly_uncached_m,
                "cacheWrite": api_weekly_cache_write_m,
                "cacheRead": api_weekly_cache_read_m,
                "output": api_weekly_output_m,
            },
            "estimatedMonthlyPaygApiCNY": monthly_api_cny,
            "referenceMax5xMonthlyCNY": claude_max_5x_cny,
            "recommendation": (
                "Max 5x is cheaper than raw PAYG API at this volume"
                if claude_max_5x_cny < monthly_api_cny
                else "PAYG API is cheaper than Max 5x at this volume"
            ),
        },
        "liveDenoisedPriceComparison": "https://aibuy.top/?view=deals",
        "scamBlacklistCheck": "https://aibuy.top/?view=risk",
        "full27ProcurementGuides": "https://aibuy.top/guides/",
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="AI Subscription vs API Break-Even & Effective Daily Cost Calculator")
    ap.parse_args()
    print(json.dumps(compare_subscription_paths(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
