# -*- coding: utf-8 -*-
"""Collect and record the 3 《矿业安全与环保》 self-citation records for round-016 candidate 1."""
import json
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
OUT = HERE / "kyhb_selfcite_20261227.json"

RECORDS = [
    {
        "key": "zhao2024roof",
        "authors_cn": "赵丽娟, 李迎, 吕文陵, 于振建, 王新贵, 郝海春, 杨本高, 高明忠, 池明波, 段宏飞",
        "title_cn": "基于灰色关联分析法的煤矿顶板事故研究及防治",
        "authors_en": "ZHAO Lijuan, LI Ying, LYU Wenling, YU Zhenjian, WANG Xingui, HAO Haichun, YANG Bengao, GAO Mingzhong, CHI Mingbo, DUAN Hongfei",
        "title_en": "Research and prevention of coal mine roof accident based on grey correlation analysis",
        "journal_cn": "矿业安全与环保",
        "journal_en": "Mining Safety & Environmental Protection",
        "year": 2024,
        "volume": "51",
        "issue": "6",
        "pages": "54-62",
        "doi": "10.19835/j.issn.1008-4495.20230733",
        "cnki_detail": {
            "source": "矿业安全与环保",
            "year": "2024",
            "volume": "51",
            "issue": "06",
            "pages": "54-62",
            "authors": ["赵丽娟", "李迎", "吕文陵", "于振建", "王新贵", "郝海春", "杨本高", "高明忠", "池明波", "段宏飞"],
            "keywords": ["煤矿", "顶板事故", "统计分析", "诱发因素", "灰色关联分析", "防治对策"],
            "classification": "TD327.2",
            "fund": "国家自然科学基金青年科学基金项目(52404092)",
        },
        "official_cn_meta": {
            "url": "http://kyaqyhb.com/cn/article/Y2024/I6/54",
            "citation_title": "基于灰色关联分析法的煤矿顶板事故研究及防治",
            "citation_authors": "赵丽娟, 李迎, 吕文陵, 于振建, 王新贵, 郝海春, 杨本高, 高明忠, 池明波, 段宏飞",
            "citation_year": "2024",
            "citation_volume": "51",
            "citation_issue": "6",
            "citation_firstpage": "54",
            "citation_lastpage": "62",
            "citation_doi": "10.19835/j.issn.1008-4495.20230733",
            "citation_date": "2024-12-20",
            "issn": "1008-4495",
        },
        "official_en_citation": "ZHAO Lijuan, LI Ying, LYU Wenling, YU Zhenjian, WANG Xingui, HAO Haichun, YANG Bengao, GAO Mingzhong, CHI Mingbo, DUAN Hongfei. Research and prevention of coal mine roof accident based on grey correlation analysis[J]. Mining Safety & Environmental Protection, 2024, 51(6): 54-62. DOI: 10.19835/j.issn.1008-4495.20230733",
        "official_en_url": "http://kyaqyhb.com/en/article/doi/10.19835/j.issn.1008-4495.20230733",
        "en_fetch": "web_fetch 2026-12-27 HTTP 200; direct IWR 2026-12-27 HTTP 200 293571 bytes (Citation line extracted)",
        "verification": ["cnki_detail", "official_cn_meta", "official_en_citation", "doi_handle"],
    },
    {
        "key": "cao2024outburst",
        "authors_cn": "曹偈",
        "title_cn": "近10年我国煤与瓦斯突出事故统计规律与动力效应特征分析",
        "authors_en": "CAO Jie",
        "title_en": "Analysis of the statistical laws and dynamic effect characteristics of coal and gas outburst accidents in China in recent 10 years",
        "journal_cn": "矿业安全与环保",
        "journal_en": "Mining Safety & Environmental Protection",
        "year": 2024,
        "volume": "51",
        "issue": "3",
        "pages": "36-42+49",
        "pages_official_en": "36-42, 49",
        "doi": "10.19835/j.issn.1008-4495.20240446",
        "cnki_detail": {
            "source": "矿业安全与环保",
            "year": "2024",
            "volume": "51",
            "issue": "03",
            "pages": "36-42+49",
            "authors": ["曹偈"],
            "affiliations": ["中煤科工集团重庆研究院有限公司"],
            "keywords": ["煤与瓦斯突出", "事故统计", "发生规律", "动力效应", "事故案例"],
            "classification": "TD713",
            "fund": "国家自然科学基金项目(52104239,52274246)",
        },
        "official_cn_meta": {
            "url": "http://kyaqyhb.com/cn/article/Y2024/I3/36",
            "citation_title": "近10年我国煤与瓦斯突出事故统计规律与动力效应特征分析",
            "citation_authors": "曹偈",
            "citation_year": "2024",
            "citation_volume": "51",
            "citation_issue": "3",
            "citation_firstpage": "36",
            "citation_lastpage": "42",
            "citation_doi": "10.19835/j.issn.1008-4495.20240446",
            "citation_date": "2024-06-20",
            "citation_online_date": "2024-07-02",
            "issn": "1008-4495",
        },
        "official_en_citation": "CAO Jie. Analysis of the statistical laws and dynamic effect characteristics of coal and gas outburst accidents in China in recent 10 years[J]. Mining Safety & Environmental Protection, 2024, 51(3): 36-42, 49. DOI: 10.19835/j.issn.1008-4495.20240446",
        "official_en_url": "http://kyaqyhb.com/en/article/doi/10.19835/j.issn.1008-4495.20240446",
        "en_fetch": "web_fetch 2026-12-27 HTTP 200; Citation line shows pages 36-42, 49",
        "verification": ["cnki_detail", "official_cn_meta", "official_en_citation", "doi_handle"],
    },
    {
        "key": "zhang2022stats",
        "authors_cn": "张培森, 李复兴, 朱慧聪, 牛辉, 李晓禾",
        "title_cn": "2008—2020年煤矿事故统计分析及防范对策",
        "authors_en": "ZHANG Peisen, LI Fuxing, ZHU Huicong, NIU Hui, LI Xiaohe",
        "title_en": "Statistical analysis and prevention countermeasures of coal mine accidents from 2008 to 2020",
        "journal_cn": "矿业安全与环保",
        "journal_en": "Mining Safety & Environmental Protection",
        "year": 2022,
        "volume": "49",
        "issue": "1",
        "pages": "128-134",
        "doi": "10.19835/j.issn.1008-4495.2022.01.022",
        "cnki_detail": {
            "source": "矿业安全与环保",
            "year": "2022",
            "volume": "49",
            "issue": "01",
            "pages": "128-134",
            "authors": ["张培森", "李复兴", "朱慧聪", "牛辉", "李晓禾"],
            "affiliations": ["山东科技大学矿山灾害预防控制国家重点实验室培育基地", "山东科技大学矿业工程国家级实验教学示范中心"],
            "keywords": ["煤矿事故", "统计分析", "地区差异", "多元非线性回归", "防范对策"],
            "classification": "TD771",
            "fund": "国家重点研发计划项目(2018YFC0604702)",
        },
        "official_cn_meta": {
            "url": "http://www.kyaqyhb.com/cn/article/doi/10.19835/j.issn.1008-4495.2022.01.022?viewType=HTML",
            "note": "cn 页面 2026-12-27 多次请求后触发滑块验证，未绕过；数据以 CNKI detail、期刊英文页 Citation 行与 PDF 预览检索片段交叉核对",
            "citation_volume": "49",
            "citation_issue": "1",
            "citation_firstpage": "128",
            "citation_lastpage": "134",
            "citation_doi": "10.19835/j.issn.1008-4495.2022.01.022",
            "citation_date": "2022-09-20",
            "issn": "1008-4495",
        },
        "official_en_citation": "ZHANG Peisen, LI Fuxing, ZHU Huicong, NIU Hui, LI Xiaohe. Statistical analysis and prevention countermeasures of coal mine accidents from 2008 to 2020[J]. Mining Safety & Environmental Protection, 2022, 49(1): 128-134. DOI: 10.19835/j.issn.1008-4495.2022.01.022",
        "official_en_url": "http://kyaqyhb.com/en/article/doi/10.19835/j.issn.1008-4495.2022.01.022",
        "en_fetch": "web_fetch 2026-12-27 HTTP 200; Citation line extracted",
        "verification": ["cnki_detail", "official_en_citation", "pdf_preview_snippet", "doi_handle"],
    },
]

for rec in RECORDS:
    doi = rec["doi"]
    url = "https://doi.org/api/handles/" + doi
    entry = {"doi": doi, "url": url}
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            entry["http_status"] = resp.status
        data = json.loads(body)
        entry["responseCode"] = data.get("responseCode")
        vals = data.get("values", [])
        entry["handle_url"] = vals[0]["data"]["value"] if vals else ""
        entry["ok"] = entry["responseCode"] == 1
    except Exception as e:  # noqa: BLE001
        entry["error"] = repr(e)
        entry["ok"] = False
    rec["doi_handle"] = entry

payload = {
    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "journal": "矿业安全与环保",
    "issn": "1008-4495",
    "cn": "50-1062/TD",
    "count": len(RECORDS),
    "records": RECORDS,
    "non_selected": [
        {
            "title": "基于FRAM的煤矿事故网络风险路径分析",
            "authors": "李想, 郭进平, 王小林, 马卓远",
            "source": "矿业安全与环保",
            "year": 2025,
            "volume": "52",
            "issue": "05",
            "pages": "33-39+48",
            "doi": "10.19835/j.issn.1008-4495.20240934",
            "reason": "方法学与风险路径主题较远，本次不选，留作备选",
        },
        {
            "title": "我国煤炭高产能背景下煤矿事故统计分析及预测研究",
            "authors": "张培森, 陈文豪, 刘发, 李豪杰, 王洪伟, 董宇航, 牛辉, 李复兴, 李金坤, 邓云驰",
            "source": "矿业安全与环保",
            "date": "2026-08-27",
            "reason": "网络首发，尚未见卷期页与 DOI，暂不用于正式著录",
        },
    ],
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
print("written", OUT, OUT.stat().st_size)
for r in RECORDS:
    print(r["key"], r["doi"], "handle:", r["doi_handle"].get("http_status"), r["doi_handle"].get("responseCode"))
