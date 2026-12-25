#!/usr/bin/env python3
"""藥物頁的「在地仿單（RCP）」區塊 —— FRTxGNN 薄殼（2026-12-25；NlTxGNN 試點後推來的第二批）。

共用程式在母 repo `.claude/local_smpc_lib.py`＋adapter `.claude/local_smpc_bdpm.py`，由 .claude/sync_site_tools.py
同步到 `tools/txgnn/.claude/`；本檔只給一份設定（adapter 名、語言、段落的在地字樣、從許可證快照取哪個欄位當鍵、
頁面文字），不重複實作抓取、切段、節錄、gate。

為什麼取 4.1（Indications thérapeutiques），不是 5.1：
  (1) 本站藥物頁已經有一個作用機轉區塊，取自**美國 FDA 仿單**（2026-11-19 起）。BDPM 的 5.1 講的也是
      作用機轉與藥效學，兩段會講同一件事，差別只在語言——加上去是重複，不是差異化。
  (2) 4.1 是「這個藥在法國核准治什麼」，頁面上目前沒有任何地方講：快速總覽的原適應症格寫
      「Non renseignée dans les données locales」（許可證快照只有 CIS 與狀態，沒有適應症文字）。
  (3) 核准適應症是各國真的會不一樣的東西，是 30 站之間最不會重複的一段文字。
  不翻譯：原文本來就是法文（本站語言），所以 2026-11-19 的「當地語言摘要＋英文原文」與 auto_translate、
  譯文 gate 一律不跑，這條線也不相依 claude CLI。

鍵：`snapshots/fr_licenses.json.gz` 的 own（CIS，例「61876780」）→ CIS_bdpm.txt 完全比對。
  對不到就列進待查清單，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。
  沒有命中的多半是歐盟集中許可（BDPM 不收），那批由 EMA EPAR 那條線處理，不在本檔範圍。

用法：
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> [--dry-run] [--out x.json] [藥 ...]
  python3 scripts/build_local_smpc_reviews.py --list     # 只列公開頁有沒有區塊（不連網）
  python3 scripts/build_local_smpc_reviews.py --check    # gate 用（不連網）
  python3 scripts/build_local_smpc_reviews.py --cache <目錄> --verify   # 對 BDPM 原頁重新切段複查
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "txgnn" / ".claude"))
import local_smpc_lib as L  # noqa: E402
import local_smpc_bdpm  # noqa: E402,F401  （只為了把 `bdpm` adapter 註冊進共用程式）

DOCS = ROOT / "docs"

CFG = {
    "site": "FRTxGNN",
    "label": "在地仿單（RCP）區塊",
    "adapter": "bdpm",
    "lang": "fr",
    "prefix": "fr-lsmpc",
    "key_name": "code CIS (BDPM)",
    "heading": "## Indications autorisées en France",
    # 插入位置：細胞毒性／安全性段之前（跟 scripts/sync_license_tables.py 的 ADD_BEFORE 同一順序）
    "before": [r"^## Cytotoxicit[ée]\b", r"^## Consid[ée]rations de [Ss][ée]curit[ée]\b",
               r"^## Conclusion et Prochaines [EÉ]tapes\b", r"^<!-- review:begin log -->",
               r"^## Journal de v[ée]rification\b", r"^## Avertissement\b"],
    "section": "4.1 Indications thérapeutiques",
    # BDPM 的 RCP 是整份 HTML，轉成文字後依標題行切段（標題行長這樣：「4.1. Indications thérapeutiques」）
    # BDPM 的 RCP 頁轉成文字後標題長這樣：「4.1. Indications thérapeutiques」；集中許可的藥品 BDPM 不放
    # RCP 全文、只連到 EMA 的法文 PDF（adapter 會跟著走），那邊 pdftotext 的標題是「4.1   Indications
    # thérapeutiques」而且可能有前導空白或換頁字元，所以兩種都認。
    "head_re": re.compile(r"^[ \t\x0c]*4[.,]?1[.)]?[ \t]*Indications\s+th[ée]rapeutiques[ \t]*:?[ \t]*$", re.M),
    "next_re": re.compile(r"^[ \t\x0c]*4[.,]?2[.)]?(?:[ \t]|$)", re.M),
    # min_len 200（Nl 試點是 60）：EMA 的法文 product information 的 4.1 常以適應症小標開頭
    # （「Arthrite juvénile idiopathique」），60 會讓節錄停在兩行小標、一句內容都沒有。
    "excerpt_opts": {"min_len": 200, "max_sent": 4, "max_len": 700, "hard_max": 1100,
                     "max_lines": 8, "min_total": 8,
                     # EMA 的法文 PI 常在 4.1 的適應症小標後就換頁（小標＋頁碼自成一頁），
                     # 預設門檻 20 會只取到小標；調高改取下一頁（仍是原文的連續片段）。
                     "min_page_len": 200,
                     # 節錄不要停在「下一個適應症小標」上（EMA 法文 PI 的 4.1 以小標分段）。
                     "tail_heading_max": 80},
    # 節錄要真的是適應症內容（程式判定，不靠人讀）
    "indication_words": re.compile(
        r"indiqu[ée]|indication|traitement|traiter|pr[ée]vention|pr[ée]venir|prophylaxie|soulag|"
        r"symptomatique|destin[ée] [àa]|contraception|diagnosti|anesth[ée]sie|analg[ée]si|substitution|"
        r"suppl[ée]mentation|vaccination|immunisation|th[ée]rapeutique|est utilis|r[ée]serv[ée] [àa]|"
        r"chez (?:l'adulte|les adultes|l'enfant|les enfants|les patients)", re.I),
    # 2026-12-25（照 NlTxGNN 的做法）：原條件（上面）不動，另加一組——4.1 有時只是一串病名
    # （「Hypertension artérielle.」），沒有任何「indiqué／traitement」字樣。那種也算合法的適應症文字，
    # 只要不是別的段落的內容（劑量、禁忌、警告）就收。
    "not_indication": re.compile(r"^\s*(?:Posologie|Contre-indications|Hypersensibilit[ée] [àa]|Ne (?:pas|doit)|"
                                 r"Mises en garde|Mode d'administration|La dose recommand[ée]e)", re.I),
    "snapshot": ROOT / "snapshots" / "fr_licenses.json.gz",
    "snapshot_key": "own",
    "drugs_dir": DOCS / "_drugs",
    "reviews_file": DOCS / "_data" / "drug_reviews.json",
    "uncertain_file": DOCS / "_data" / "drug_reviews_uncertain.json",
    # 切段結果（整段 4.1 原文＋來源頁轉成文字後的 sha256）：gate 用它把區塊重算一次；--verify 對原頁複查
    "sections_file": ROOT / "config" / "local_smpc_sections.json",
    "uncertain_source": "local smpc",
    "uncertain_issue": "Aucune rubrique 4.1 d'un RCP français (BDPM) trouvée pour cette page",
    # 待查清單裡的說明字樣（共用程式的預設是荷蘭文，試點站留下的；這裡換成本站語言）
    "why_no_key": "aucun {key} pour ce médicament dans {snap}",
    "why_no_section": "pas de rubrique {section} dans ce document",
    "why_unusable": "(rubrique {section} sans texte exploitable)",
    "max_candidates": 6,
    "via": "ANSM BDPM, CIS_bdpm.txt + page RCP (extrait)",
    # 頁面文字（法文；全部由程式填）
    "lead": ("Le texte ci-dessous est repris littéralement de la rubrique {section} du résumé des caractéristiques "
             "du produit (RCP) français de {product} (code CIS {licence_id}), publié par l'{regulator}. "
             "Il s'agit de l'indication autorisée en France de ce médicament lui-même, et non d'une prédiction "
             "de cette page. D'autres médicaments contenant la même substance active peuvent avoir une "
             "indication autorisée différente."),
    "tail": ("Source : [{title}]({url}), rubrique {section} ; code CIS {licence_id} ; "
             "date d'AMM : {doc_date} ; consulté le {accessed}."),
    "source_title": "{product} — RCP ({regulator})",
    "summary": "La rubrique {section} du RCP français de {product} est citée",
    "finding": ("頁面原本沒有法國核准適應症的原文（快速總覽的原適應症格寫「Non renseignée dans les données locales」）。"
                "核准適應症是藥品本身的事實、不是模型預測，依 ANSM BDPM 的法文 RCP 4.1 原文節錄補上一個區塊，"
                "附可點的出處、CIS 代碼、AMM 日期與取用日期。模型預測、證據等級與其他正文不動。"),
    "note": ("L'indication autorisée ne figurait pas dans les données rassemblées pour ce rapport ; cette rubrique "
             "cite la rubrique {section} du RCP français publié par l'{regulator}."),
    "method": "scripts/build_local_smpc_reviews.py（2026-12-25 建；共用程式 tools/txgnn/.claude/local_smpc_lib.py＋local_smpc_bdpm.py）",
    "reason_no_candidate": ("aucun des {n} codes CIS de ce médicament ne correspond à une spécialité à substance "
                            "active unique dans CIS_bdpm.txt (les associations à plusieurs substances actives ne sont "
                            "pas utilisées : leur rubrique 4.1 décrit l'association, pas cette substance)"),
    "reason_no_section": "les RCP trouvés dans la BDPM ne contiennent pas de rubrique {section} exploitable",
}


def gate_errors():
    """gate（scripts/check_seo_docs.py）用。"""
    return L.gate_errors(CFG)


if __name__ == "__main__":
    sys.exit(L.main(CFG))
