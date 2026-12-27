#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 2027–2100 年母亲节 / 父亲节可订阅 iCalendar (.ics) 文件。

规则（美国及中国常用日期）：
  母亲节 = 每年 5 月的第二个星期日
  父亲节 = 每年 6 月的第三个星期日
仅使用 Python 标准库，重新生成：python3 generate.py
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START_YEAR = 2027
END_YEAR = 2100
DTSTAMP = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")

RULES = {
    "mother": {
        "month": 5,
        "nth": 2,
        "summary": "母亲节 Mother's Day",
        "description": "5 月的第二个星期日",
        "uid": "mothers-day-{year}@parents-day-calendar",
    },
    "father": {
        "month": 6,
        "nth": 3,
        "summary": "父亲节 Father's Day",
        "description": "6 月的第三个星期日",
        "uid": "fathers-day-{year}@parents-day-calendar",
    },
}


def nth_sunday(year: int, month: int, n: int) -> dt.date:
    """返回某年某月的第 n 个星期日。"""
    first = dt.date(year, month, 1)
    offset = (6 - first.weekday()) % 7  # Python: 周一=0 ... 周日=6
    return first + dt.timedelta(days=offset + 7 * (n - 1))


def ical_escape(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
    )


def fold_line(line: str, limit: int = 75) -> str:
    """按 RFC 5545 在 75 字节处折行，不拆断 UTF-8 多字节字符。"""
    if len(line.encode("utf-8")) <= limit:
        return line
    chunks: list[str] = []
    cur = ""
    cur_bytes = 0
    for ch in line:
        size = len(ch.encode("utf-8"))
        if cur_bytes + size > limit:
            chunks.append(cur)
            cur = " " + ch
            cur_bytes = 1 + size
        else:
            cur += ch
            cur_bytes += size
    chunks.append(cur)
    return "\r\n".join(chunks)


def make_event(year: int, rule: dict) -> dict:
    day = nth_sunday(year, rule["month"], rule["nth"])
    return {
        "uid": rule["uid"].format(year=year),
        "date": day,
        "summary": rule["summary"],
        "description": rule["description"],
    }


def build_calendar(cal_name: str, cal_desc: str, color: str, events: list[dict]) -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//parents-day-calendar//Parents Day Calendar 2027-2100//ZH",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{ical_escape(cal_name)}",
        f"X-WR-CALDESC:{ical_escape(cal_desc)}",
        "X-WR-TIMEZONE:Asia/Shanghai",
        f"X-APPLE-CALENDAR-COLOR:{color}",
        "REFRESH-INTERVAL;VALUE=DURATION:PT24H",
        "X-PUBLISHED-TTL:PT24H",
    ]
    for ev in sorted(events, key=lambda e: (e["date"], e["uid"])):
        start = ev["date"]
        end = start + dt.timedelta(days=1)
        lines += [
            "BEGIN:VEVENT",
            f"UID:{ev['uid']}",
            f"DTSTAMP:{DTSTAMP}",
            f"DTSTART;VALUE=DATE:{start.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{end.strftime('%Y%m%d')}",
            f"SUMMARY:{ical_escape(ev['summary'])}",
            f"DESCRIPTION:{ical_escape(ev['description'])}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold_line(line) for line in lines) + "\r\n"


def main() -> None:
    mothers = [make_event(y, RULES["mother"]) for y in range(START_YEAR, END_YEAR + 1)]
    fathers = [make_event(y, RULES["father"]) for y in range(START_YEAR, END_YEAR + 1)]

    outputs = {
        "mothers-day.ics": (
            "母亲节 Mother's Day（2027–2100）",
            "每年 5 月的第二个星期日，已内置 2027–2100 年全部日期。",
            "#E8607A",
            mothers,
        ),
        "fathers-day.ics": (
            "父亲节 Father's Day（2027–2100）",
            "每年 6 月的第三个星期日，已内置 2027–2100 年全部日期。",
            "#3F7CAC",
            fathers,
        ),
        "parents-days.ics": (
            "母亲节 & 父亲节 Parents' Days（2027–2100）",
            "母亲节（5 月第二个星期日）与父亲节（6 月第三个星期日），已内置 2027–2100 年全部日期。",
            "#7C5CBF",
            mothers + fathers,
        ),
    }

    for filename, (name, desc, color, events) in outputs.items():
        (ROOT / filename).write_bytes(build_calendar(name, desc, color, events).encode("utf-8"))
        print(f"{filename}: {len(events)} events")

    print(f"母亲节: {mothers[0]['date']} … {mothers[-1]['date']}")
    print(f"父亲节: {fathers[0]['date']} … {fathers[-1]['date']}")


if __name__ == "__main__":
    main()
