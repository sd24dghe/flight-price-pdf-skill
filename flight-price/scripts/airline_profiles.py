#!/usr/bin/env python3
"""Static Chinese airline labels, profiles, and itinerary comfort ratings.

Keep this data inside the script so the agent never has to fetch or emit
airline descriptions during a price scan.
"""

from __future__ import annotations

from typing import Any, Iterable


AIR_CN = {
    "UO": "香港快运航空", "NH": "全日空", "CX": "国泰航空", "JL": "日本航空",
    "MU": "中国东方航空", "MF": "厦门航空", "9C": "春秋航空",
    "CA": "中国国际航空", "CZ": "中国南方航空", "BR": "长荣航空",
    "TR": "酷航", "VJ": "越捷航空", "ZE": "易斯达航空", "LJ": "真航空",
    "7C": "济州航空", "KE": "大韩航空", "OZ": "韩亚航空", "TG": "泰国国际航空",
    "SQ": "新加坡航空", "PR": "菲律宾航空", "EY": "阿提哈德航空",
    "EK": "阿联酋航空", "QR": "卡塔尔航空", "LH": "汉莎航空",
    "AY": "芬兰航空", "BA": "英国航空", "AF": "法国航空", "KL": "荷兰皇家航空",
    "TK": "土耳其航空", "LX": "瑞士国际航空", "OS": "奥地利航空",
    "SK": "北欧航空", "FZ": "迪拜航空", "5J": "宿务太平洋航空",
    "AK": "亚洲航空", "D7": "亚洲航空X", "FD": "泰国亚洲航空",
    "HU": "海南航空", "3U": "四川航空", "FM": "上海航空",
    "ZH": "深圳航空", "HO": "吉祥航空", "GJ": "长龙航空",
}


AIRLINES = {
    "UO": {
        "name": "香港快运航空", "kind": "低成本", "hub": "香港",
        "alliance": "—",
        "note": "国泰航空集团旗下低成本航司，行李与餐食通常需按需加购。",
    },
    "NH": {
        "name": "全日空", "kind": "全服务", "hub": "东京",
        "alliance": "星空联盟",
        "note": "日本全服务航司，以东京为枢纽；服务细节以出票舱位为准。",
    },
    "CX": {
        "name": "国泰航空", "kind": "全服务", "hub": "香港",
        "alliance": "寰宇一家",
        "note": "香港基地全服务航司，长途航线网络成熟。",
    },
    "JL": {
        "name": "日本航空", "kind": "全服务", "hub": "东京",
        "alliance": "寰宇一家",
        "note": "日本全服务航司，以东京羽田和成田为主要枢纽。",
    },
    "MU": {
        "name": "中国东方航空", "kind": "全服务", "hub": "上海",
        "alliance": "天合联盟",
        "note": "中国全服务航司，以上海为主要枢纽。",
    },
    "MF": {
        "name": "厦门航空", "kind": "全服务", "hub": "厦门",
        "alliance": "天合联盟",
        "note": "中国全服务航司，以厦门和福州为主要基地。",
    },
    "9C": {
        "name": "春秋航空", "kind": "低成本", "hub": "上海",
        "alliance": "—",
        "note": "中国低成本航司，基础票价通常不含托运行李与餐食。",
    },
    "CA": {
        "name": "中国国际航空", "kind": "全服务", "hub": "北京",
        "alliance": "星空联盟",
        "note": "中国载旗航司，以北京为主要枢纽。",
    },
    "CZ": {
        "name": "中国南方航空", "kind": "全服务", "hub": "广州",
        "alliance": "无联盟",
        "note": "中国全服务航司，以广州和北京为主要枢纽，与多航司合作。",
    },
    "BR": {
        "name": "长荣航空", "kind": "全服务", "hub": "台北",
        "alliance": "星空联盟",
        "note": "以台北为枢纽的全服务航司，长途服务口碑较好。",
    },
    "TR": {
        "name": "酷航", "kind": "低成本", "hub": "新加坡",
        "alliance": "—",
        "note": "新加坡航空集团旗下低成本航司，行李与餐食需按需加购。",
    },
    "VJ": {
        "name": "越捷航空", "kind": "低成本", "hub": "胡志明市/河内",
        "alliance": "—",
        "note": "越南低成本航司，基础票价不含托运行李。",
    },
    "ZE": {
        "name": "易斯达航空", "kind": "低成本", "hub": "首尔",
        "alliance": "—",
        "note": "韩国低成本航司，行李权益以具体票价套餐为准。",
    },
    "LJ": {
        "name": "真航空", "kind": "低成本", "hub": "首尔",
        "alliance": "—",
        "note": "大韩航空集团旗下低成本航司。",
    },
    "7C": {
        "name": "济州航空", "kind": "低成本", "hub": "济州/首尔",
        "alliance": "—",
        "note": "韩国低成本航司，托运行李与餐食通常需加购。",
    },
    "KE": {
        "name": "大韩航空", "kind": "全服务", "hub": "首尔",
        "alliance": "天合联盟",
        "note": "韩国全服务航司，以首尔仁川为主要枢纽。",
    },
    "OZ": {
        "name": "韩亚航空", "kind": "全服务", "hub": "首尔",
        "alliance": "星空联盟",
        "note": "韩国全服务航司，以首尔为主要枢纽。",
    },
    "TG": {
        "name": "泰国国际航空", "kind": "全服务", "hub": "曼谷",
        "alliance": "星空联盟",
        "note": "泰国载旗航司，以曼谷素万那普为主要枢纽。",
    },
    "SQ": {
        "name": "新加坡航空", "kind": "全服务", "hub": "新加坡",
        "alliance": "星空联盟",
        "note": "新加坡载旗航司，以新加坡樟宜为枢纽，以长途服务见长。",
    },
    "PR": {
        "name": "菲律宾航空", "kind": "全服务", "hub": "马尼拉",
        "alliance": "无联盟",
        "note": "菲律宾载旗航司，以马尼拉为主要枢纽。",
    },
    "EY": {
        "name": "阿提哈德航空", "kind": "全服务", "hub": "阿布扎比",
        "alliance": "无联盟",
        "note": "阿联酋国家航空，以阿布扎比为枢纽，国际中转网络成熟。",
    },
    "EK": {
        "name": "阿联酋航空", "kind": "全服务", "hub": "迪拜",
        "alliance": "无联盟",
        "note": "以迪拜为枢纽的大型全服务航司，长途航线覆盖广。",
    },
    "QR": {
        "name": "卡塔尔航空", "kind": "全服务", "hub": "多哈",
        "alliance": "寰宇一家",
        "note": "卡塔尔载旗航司，以多哈为枢纽，长期以国际中转为主。",
    },
    "LH": {
        "name": "汉莎航空", "kind": "全服务", "hub": "法兰克福/慕尼黑",
        "alliance": "星空联盟",
        "note": "德国载旗航司，以法兰克福和慕尼黑为主要枢纽。",
    },
    "AY": {
        "name": "芬兰航空", "kind": "全服务", "hub": "赫尔辛基",
        "alliance": "寰宇一家",
        "note": "芬兰载旗航司，以赫尔辛基为枢纽，亚洲—欧洲中转较常见。",
    },
    "BA": {
        "name": "英国航空", "kind": "全服务", "hub": "伦敦",
        "alliance": "寰宇一家",
        "note": "英国载旗航司，以伦敦希思罗为主要枢纽。",
    },
    "AF": {
        "name": "法国航空", "kind": "全服务", "hub": "巴黎",
        "alliance": "天合联盟",
        "note": "法国载旗航司，以巴黎戴高乐为主要枢纽。",
    },
    "KL": {
        "name": "荷兰皇家航空", "kind": "全服务", "hub": "阿姆斯特丹",
        "alliance": "天合联盟",
        "note": "荷兰载旗航司，以阿姆斯特丹史基浦为主要枢纽。",
    },
    "TK": {
        "name": "土耳其航空", "kind": "全服务", "hub": "伊斯坦布尔",
        "alliance": "星空联盟",
        "note": "土耳其载旗航司，以伊斯坦布尔为枢纽，中转航线覆盖广。",
    },
    "LX": {
        "name": "瑞士国际航空", "kind": "全服务", "hub": "苏黎世",
        "alliance": "星空联盟",
        "note": "瑞士载旗航司，以苏黎世为主要枢纽。",
    },
    "OS": {
        "name": "奥地利航空", "kind": "全服务", "hub": "维也纳",
        "alliance": "星空联盟",
        "note": "奥地利载旗航司，以维也纳为主要枢纽。",
    },
    "SK": {
        "name": "北欧航空", "kind": "全服务", "hub": "哥本哈根/斯德哥尔摩/奥斯陆",
        "alliance": "天合联盟",
        "note": "北欧全服务航司，覆盖丹麦、瑞典和挪威主要枢纽。",
    },
    "FZ": {
        "name": "迪拜航空", "kind": "低成本", "hub": "迪拜",
        "alliance": "—",
        "note": "迪拜低成本航司，与阿联酋航空有广泛合作，行李按票价套餐区分。",
    },
    "5J": {
        "name": "宿务太平洋航空", "kind": "低成本", "hub": "马尼拉",
        "alliance": "—",
        "note": "菲律宾低成本航司，基础票价通常不含托运行李与餐食。",
    },
    "AK": {
        "name": "亚洲航空", "kind": "低成本", "hub": "吉隆坡",
        "alliance": "—",
        "note": "马来西亚低成本航司，行李与餐食需按需加购。",
    },
    "D7": {
        "name": "亚洲航空X", "kind": "低成本", "hub": "吉隆坡",
        "alliance": "—",
        "note": "亚洲航空集团的长途低成本航司。",
    },
    "FD": {
        "name": "泰国亚洲航空", "kind": "低成本", "hub": "曼谷",
        "alliance": "—",
        "note": "泰国低成本航司，行李与餐食需按需加购。",
    },
    "HU": {
        "name": "海南航空", "kind": "全服务", "hub": "海口/北京",
        "alliance": "无联盟",
        "note": "中国全服务航司，国际航线以北京和深圳等地为主。",
    },
    "3U": {
        "name": "四川航空", "kind": "全服务", "hub": "成都",
        "alliance": "无联盟",
        "note": "中国全服务航司，以成都为主要枢纽。",
    },
    "FM": {
        "name": "上海航空", "kind": "全服务", "hub": "上海",
        "alliance": "天合联盟",
        "note": "中国东方航空旗下全服务航司。",
    },
    "ZH": {
        "name": "深圳航空", "kind": "全服务", "hub": "深圳",
        "alliance": "星空联盟",
        "note": "中国国际航空旗下全服务航司。",
    },
    "HO": {
        "name": "吉祥航空", "kind": "全服务", "hub": "上海",
        "alliance": "星空联盟优连伙伴",
        "note": "中国民营全服务航司，以上海为主要基地。",
    },
    "GJ": {
        "name": "长龙航空", "kind": "全服务", "hub": "杭州",
        "alliance": "无联盟",
        "note": "中国民营航司，以杭州为主要基地。",
    },
}


def airline_label(code: str) -> str:
    if not code:
        return "—"
    profile = AIRLINES.get(code)
    if profile:
        return f"{profile['name']} {code}"
    return f"{AIR_CN.get(code, code)} {code}"


def comfort_rating(row: dict[str, Any]) -> tuple[int, str]:
    stops = int(row.get("stops") or 0)
    minutes = int(row.get("dur") or 0)
    if minutes <= 0:
        return 0, "—"
    if stops == 0:
        return (5, "舒适") if minutes <= 360 else (4, "较舒适")
    if stops == 1:
        return (3, "一般") if minutes <= 780 else (2, "较累")
    return 1, "紧凑"


def comfort_label(row: dict[str, Any]) -> str:
    score, label = comfort_rating(row)
    if score == 0:
        return "—"
    return f"{'●' * score}{'○' * (5 - score)} {label}"


def comfort_short(row: dict[str, Any]) -> str:
    return comfort_rating(row)[1]


def airline_profile(code: str) -> dict[str, str] | None:
    return AIRLINES.get(code)


def profile_codes(rows: Iterable[dict[str, Any]], limit: int | None = None) -> list[str]:
    codes: list[str] = []
    for row in rows:
        code = str(row.get("air") or row.get("airline") or "")
        if code in AIRLINES and code not in codes:
            codes.append(code)
        if limit is not None and len(codes) >= limit:
            break
    return codes
