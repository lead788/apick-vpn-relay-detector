#!/usr/bin/env python3
"""VPN·중계 접속 탐지 — IP 목록 중 VPN·중계 접속·토르를 쓴 접속을 골라 표시합니다. 부정 가입 점검용입니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
