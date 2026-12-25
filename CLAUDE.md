# FRTxGNN - Claude CLI 使用指引

本 repo 的維運以母 repo（yao-care/txgnn）CLAUDE.md 為準；本檔只記本站自己的機制。

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」兩節）與 UsTxGNN（第一個試做站）。
本站的規則與程式都在本 repo，頁面上的查核框與查核紀錄表用法文，依據是 BDPM（Base de données publique des médicaments）；在地字樣集中在 `src/frtxgnn/regulatory/site_config.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、免責聲明前的查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/frtxgnn/regulatory/page_format.py` | 頁首＝Quick Overview 等級格的**第一個**等級（主預測）；這是本站產線原本的行為（2026-11-12 實測，見 site_config 的 HEADER_RULE_NOTE），不照 Tw 整格取最高。頁首 N/A 且沒有預測的頁不重算 |
| 撤回預測 | `src/frtxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `scripts/sync_license_tables.py`（程式表前後有 `<!-- licenses:begin/end -->`，2026-11-24 起）、`snapshots/fr_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/frtxgnn/regulatory/licenses.py` | 快照存事實層、本藥號碼、程式表列；gate 依快照驗程式區塊、號碼屬於本藥、狀態列與張數列＝事實層、表格列狀態不跟事實相反 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本（或改寫前後目錄）把正文刪改轉成 correct 紀錄；site_config 的 COMMITS／REGEN_COMMITS 是 2026-10-31～11-06 的刪改與 AI 重產提交 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證，只列待查、不改頁面 |
| gate | `scripts/check_seo_docs.py` 第 17–20 項 | 紀錄都已套用、許可證＝快照、頁首＝主預測等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、每週許可證排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（每週排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 正文裡跟許可證事實矛盾、直接刪掉的子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 780 筆紀錄（511 頁；
其中 2 筆因報告在 11 月經 AI 重產、原句已不在頁面，標 resolved_by_regeneration）。
另外 2026-11-09 每週排程後 BDPM 有許可轉為註銷、正文仍寫「全部有效」的 5 頁（dalteparin、diosmin、docetaxel、letrozole、molsidomine），2026-11-12 以 5 筆 correct 紀錄（id fr-lic-20261112-*）只刪矛盾子句。
2026-11-12 正文許可證張數／狀態對事實層與證據包的掃描，以 10 筆 `fr-lic-20261112-*` 更正：fluvastatin、povidone、riluzole、ezetimibe（有效張數）、moxonidine（寫全註銷，實為全有效）、travoprost、simoctocog_alfa、finasteride（11-06 刪句後留下「也已註銷」的殘句）、primaquine（寫已無有效 AMM）、panobinostat（下一步的「(AMM annulées)」）。證據包只收前 20 張（partial）的頁在「下一步」寫「(AMM annulées)」的約 15 頁，前 20 張全 active、其餘未收，無法證明錯，未改。
2026-11-15 下載 BDPM 全量（CIS_bdpm、CIS_COMPO_bdpm）依成分代碼重算這批頁：22 頁以 `fr-lic-20261115-*` 更正——dasatinib、levodopa、tacrolimus、ustekinumab 全部 AMM 有效，拿掉「(AMM annulées)」；其餘大多數有效、少數廢止／歸檔，改成「(la plupart des AMM sont actives ; certaines sont abrogées ou archivées)」；entecavir（BARACLUDE 口服液實為有效）、fluconazole（廢止的是懸浮粉劑與膠囊，不是輸注液）、ketoprofen（列的劑型不是廢止的那些）照 BDPM 改寫。histidine、levetiracetam 講「已註銷 AMM」的待辦句確有廢止產品，不改。
2026-11-12 許可證表格列狀態對事實層（母目錄 check_drug_page.py --row-status）：20 列 BDPM「Autorisation active」的號碼格標成「(annulée)／(abrogée)」（拿掉標註）、10 列寫 active 但 BDPM 為「Autorisation archivée／abrogée」（改成原文 archivée／abrogée），以 30 筆 `fr-row-20261112-*` correct 紀錄更正（依證據包原始狀態逐列確認）。

## 新資料查不到的許可證（2026-11-17）

11-16 每週排程列出 40 張「新資料查不到」的 CIS（涵蓋 99.3%，沒開 issue）。2026-11-17 用戶要求確認實際狀態：下載 BDPM 同日全部公開檔逐號比對——
40 張都不在 CIS_bdpm.txt，但全在 CIS_CIP_bdpm.txt（包裝層級，Présentation active、有 Déclaration de commercialisation），BDPM 產品頁
（https://base-donnees-publique.medicaments.gouv.fr/medicament/<CIS>/extrait，「Dernière mise à jour le 03/11/2026」）40 張都寫「Statut de l'autorisation : Valide」，
證據包原本就是 Autorisation active，所以頁面不用改。CIS_bdpm.txt 本身不完整：同日 CIS_CIP 另有 478 個 CIS 不在 CIS_bdpm。
兩份檔與產品頁都沒有的號 0 張。
- `scripts/license_adapter.py`：下載網址改成 https 的 /download/file/<檔名>（舊的 index.php 路徑 301 到 http，雲端環境走不通）；另下載 CIS_CIP_bdpm.txt，
  只在 CIS_CIP 的本站 CIS 逐張讀產品頁，寫 Valide 的收成「Autorisation active」，其他寫法不收（包裝狀態不等於 AMM 狀態：兩份都有的 CIS 裡 593 個
  Autorisation abrogée 仍有 Présentation active，所以不拿包裝狀態推定）。兩份檔都沒有、產品頁 404 的本站 CIS 由 preprocess 標
  `license_status: cancelled`＋`bdpm_not_listed`（第一次發現日；BDPM 連 abrogée／archivée 都收，整個不收＝已不是現行許可），又出現就取消；
  任一份檔下載失敗、兩份合計少於 15,000 個 CIS、或產品頁讀不到時不判定。`confirmed_absent()` 讓排程把這些列成「主管機關現行清單確認已不列」，不算「查不到」。
- 2026-11-24（用戶決定，反覆跳動防呆，見母 repo CLAUDE.md）：`verify(cis)` 讀 BDPM 產品頁的「Statut de l'autorisation」並換成 CIS_bdpm 的寫法（Valide→Autorisation active、Archivée→Autorisation archivée…）；排程遇到 28 天內翻回去的狀態變更時，產品頁確認新狀態才寫回，否則保留現狀、開 issue（11-13 那次的 10 張依產品頁都會擋下）。
- 2026-11-17 排程：新資料涵蓋 100%（5,820 張），狀態變動 0、改頁 0。

## 依 BDPM 物質代碼補收同成分 AMM（2026-11-24）

用戶 2026-11-24 決定「依成分補進證據包」「全站但排除離子類」：raloxifene、quinapril 的證據包只收到已廢止的舊 AMM，BDPM 另有現行 AMM。原因是 collectors/frfda.py 依 data/processed/drug_mapping.csv 的成分名對 DrugBank ID，
drug_mapping 只認得「RALOXIFÈNE (CHLORHYDRATE DE)」這種寫法，同一成分寫成「CHLORHYDRATE DE RALOXIFÈNE」（BDPM 物質代碼同為 79270）就收不到；不是新註冊的 AMM。
- `scripts/add_current_amm.py --cis CIS_bdpm.txt --compo CIS_COMPO_bdpm.txt [--dry-run] [--report out.tsv]`：本藥的物質代碼＝證據包既有 CIS 的 SA 列中、成分名跟 drug_mapping 對到本藥 DrugBank ID 的成分名完全相同的列（不去鹽類，避免 FLUORURE DE SODIUM→sodium）；
  現行 CIS_COMPO 有這些代碼、不在證據包的 CIS 照原規則補收（複方照收，只收 CIS_bdpm 有的 CIS，status＝CIS_bdpm 第 5 欄），欄位照 10-31 補入的格式並記 source（物質代碼、檔案日期）與 added；
  records 照原收集器最多 20 筆（單方優先），其餘記在 bdpm_not_stored 並算進 total_matches。只加不刪、可重複執行。
- 不擴充的離子／抗衡離子證據包（EXCLUDE，drug_mapping 本來就把鹽類成分名對到裸離子 DrugBank ID）：sodium（試跑會收 153 張：氯化鈉輸液、DURAPHAT 氟化鈉、fusidate de sodium）、potassium（65 張補鉀劑）、
  calcium（62 張，多是 FOLINATE DE CALCIUM）、zinc（16 張鋅鹽）、aluminium（10 張 MAALOX 等制酸劑）、ammonium（0 張）、magnesium、chloride（本站目前沒有這兩個證據包）。
- 2026-11-24 第一次跑（BDPM 全量檔 2026-11-24）：333 個證據包補 5,237 筆（存進 records 1,101 筆、超過上限只算張數 4,136 筆；其中 182 個證據包有原規則因成分名寫法漏收的 1,365 張，其餘是原規則對得到、只因 20 筆上限沒存的）；
  raloxifene 補 9 張現行（含 EVISTA 67365141）、quinapril 補 QUINAPRIL BIOGARAN 61168571 與 3 張複方。196 頁概覽表狀態列／張數列由程式同步。
- 正文依舊證據包寫的張數與「全部有效／沒有有效 AMM」：checker M3 抓到 61 句，另寫一支更寬的偵測（同句有 AMM／autorisation 字樣、數字不等於事實層總數／有效數／非有效數，或有否定與全稱字樣）全量掃 196 頁，
  再找到 40 句（checker 漏抓的例：verapamil「n'a plus d'AMM valide」、maprotiline「Aucune AMM n'est enregistrée」）；101 句改寫成事實層張數（90 筆新的 `fr-lic-20261124-*`、11 筆 11-06 紀錄同 id 重發，前版存 history；
  rivastigmine 的 11-06 刪句紀錄改錨）。只講表上幾張的句子改成明講「tableau ci-dessus」並補總數；待辦條目（bendamustine「des deux AMM」等）照規則不改。寬偵測複查剩 38 句，都是改寫後張數一致或不是張數句。
  `fr-lic-20261124-raloxifene-1`、`quinapril-1`（同日加的「證據包只收到舊 AMM」加註）撤回。checker 全量 0、gate 通過。
- `.github/workflows/license-refresh.yml` 在 license_refresh 前先跑這支（下載 CIS_bdpm.txt、CIS_COMPO_bdpm.txt），之後成分名寫法漏收或新註冊的同成分 AMM 會自動補進證據包；正文張數若因此矛盾，排程照常擋下該頁、要另寫紀錄。

## 程式產生許可證表、正文張數自動改寫（2026-11-24）

用戶 2026-11-24 決定（30 站「許可證張數與狀態不再每週過期」）：每週排程只改得到概覽表狀態列／張數列，市場段落的 AI 自由格式許可證表（號碼格夾「(annulée)」、適應症欄全是「Non renseignée」）與正文張數句每週過期、checker 擋頁。
- A. `scripts/sync_license_tables.py`：「## Informations de Marché en France」段落的第一張表換成程式依證據包（tfda.records）產生的表
  `| Numéro d'AMM | Nom du Produit | Forme Pharmaceutique | Titulaire | Statut |`：列＝證據包全部紀錄（最多 20 筆），Active 在前；狀態＝BDPM Statut administratif 原文簡寫（Active／Abrogée／Archivée／Suspendue），
  bdpm_not_listed 的號碼寫「Ne figure plus dans la BDPM」；表後一句來源，證據包只收到部分 AMM 時加「Les données ne contiennent qu'une partie des autorisations ; la liste peut être incomplète.」；沒有紀錄時一句 NONE_LINE。
  2026-11-24 換表 786 頁、段落原本沒有表的 14 頁補表；`--migrate` 時拿掉緊鄰舊表、只講「表上列了幾筆」的句子或子句（CAPTION／CAP_CLAUSE），`--captions` 另掃整個市場段落（39 頁）；
  查核紀錄的更正文字所在的句子不動。錨在舊表列上的 30 筆 `fr-row-20261112-*` 標 `status: superseded`＋`superseded_by`（紀錄保留、頁面不顯示框）。
  快照存 rows／total（build_license_snapshot.py 用 rows_of），gate（licenses.py program_block_problems）驗程式區塊＝重算結果、市場段落不准有非程式表；
  `license_adapter.py` 的 `sync_tables` 讓每週排程對狀態有變的藥重排，`PAGE_NOTE` 放行程式區塊的非表格行；`build_license_snapshot.py` 結尾再全站重排一次（證據包補收、狀態沒變的藥也跟上）；
  `sync_notes_to_docs.py` 整頁重寫時用 `carry_block` 移植舊頁的程式區塊。
- B. `src/frtxgnn/regulatory/count_prose.py`、`scripts/rewrite_license_counts.py`（照 Kr／My 移植，法文句型）：「N AMM valides (sur M)」「N AMM sur M sont valides」「N des M AMM」「Au total, N AMM」「Les N AMM … sont valides」
  依快照事實層改寫；有保留、講表上筆數、相對數、劑型或廠商或單方子集、partial 頁不動；0／1 張（單複數配合）、說全部有效而事實不符的不改、列待查。
  `apply_drug_reviews.py`（非 --check）與 `build_license_snapshot.py` 結尾自動跑；gate 第 22 項擋「再跑一次會變」。2026-11-24 改寫 4 頁 4 句（estriol、lanreotide、micafungin、tretinoin 的「N AMM valides sur N」），判斷不了 1 句（bendamustine 待辦「des deux AMM」）列待查。
- 待查清單另加 55 句仍講舊表筆數的句子（source：程式許可證表取代舊表後…；34 句是查核紀錄的更正文字，例 oxaliplatin「Au total, 10 AMM sont recensées; seules les 5 premières sont listées ici.」，要同 id 重發改寫）。
- 驗證：checker 全量 0（改前 0）、gate exit 0；另寫的寬偵測（同句有 AMM 字樣、數字不在事實層任一讀法或程式表列數）全量掃，剩 31 句：講舊表筆數 21 句（已列待查）、partial 頁的「toutes valides」與前 20 筆一致 5 句、子集拆分張數正確 4 句、待辦 1 句。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 768 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Actuellement, les données détaillées sur le mécanisme d'action ne sont pas disponibles dans les données compilées pour c」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `fr-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（français）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：659 頁寫入紀錄（美國仿單 566、ChEMBL 93），109 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；同頁第二句起補 1 筆紀錄（id 結尾 -2）；ChEMBL 譯文（詞組清單）後補句號 93 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；同頁重複引用同一段節錄的 1 筆改成指向上方節錄的一句（附同一個來源連結）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 109 項 → 0；找到來源 8 頁（8 筆：美國仿單 8、ChEMBL 0），仍查不到的 101 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`fr-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，95 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Indication d'origine : Non renseignée dans les données locales」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：BDPM 的 AMM。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：abatacept「Indication d'origine : Non renseignée dans les données locales」→「En France, AMM dans la BDPM : 5 (valides : 5)」；2026-11-19 改了 432 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site FRTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 第二輪：查核紀錄更正文字與說明裡的張數、舊表筆數（2026-11-24）

用戶 2026-11-24 第二輪決定（程式許可證表與正文張數改由程式維護後，查核紀錄裡寫死的張數不會跟著更新）：
- 張數樣板：`site_config.T["figures"]`（`reviews_from_edits.py` 寫紀錄說明時用）改成不寫數字（「Les nombres et statuts à jour des AMM figurent dans l'Aperçu rapide et dans le tableau des informations de marché.」）；既有說明用這個樣板寫死張數的 709 筆同 id 重發（前版存 history，reason「程式許可證表／正文張數改由程式維護，2026-11-24 用戶決定」）。
- 更正文字（replacement）寫死張數或講舊表筆數（「seules les 5 premières sont listées ici」「Principales AMM (5 sur 19)」「12 AMM sur 14 sont valides」「(7 AMM valides sur 7)」等）的 140 筆同 id 重發：改成指向程式表與概覽表（「Les AMM recensées figurent dans le tableau ci-dessous／ci-dessus」「statut des AMM : voir l'Aperçu rapide」），哪張註銷、哪個劑型、哪個廠商的事實照留；ambrisentan、moxonidine、triptorelin 的紀錄把 claim 擴成整句（undo_retired 先還原原句再套）；錨在被改寫文字上的 isotretinoin-2、rivastigmine-1（11-06）改錨。
- 一般正文同類句子 16 句寫新紀錄 `fr-lic-20261124b-*`（待查清單 7 句、bendamustine 待辦 1 句，另寫的寬偵測在市場段落掃出、第一輪待查清單沒列的 8 句：amoxicillin、carvedilol、diosmin、risperidone、progesterone、tadalafil 的「Les 5 premières／principales…」，cysteine、sofosbuvir 的「Les N autres sont…」）；bendamustine 待辦「des deux AMM」只拿掉錯的前提（BDPM 6 張）。
- 待查清單 11-24 新增的 56 項全部標 resolved（附 record_ids 或理由：isoflurane、remimazolam、ritonavir 的更正文字沒有張數，只重發說明；benazepril、donepezil 的「dispose d'AMM actives」依事實層成立）。
- 沒改：42 筆紀錄的說明是附資料日期的查證依據（「d'après la BDPM (données du 2026-11-13), les 16 AMM … sont actives」），照原樣保留；正文其他寫死張數的句子（寬偵測 285 句，多是「N AMM valides sur M」）由 B（rewrite_license_counts.py）維護或第一輪已判定。
- 驗證：apply --check 0、gate exit 0、checker 全量 0（改前 0；中途 3 句 M3 已改寫）；last_modified_at 正文有變的頁為 2026-11-24。

## 缺市場段落的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有市場段落、證據包卻有許可證紀錄的，
`scripts/sync_license_tables.py` 的 `add_section` 在安全性段之前（沒有就結論、查核紀錄、免責聲明段之前）補「## Informations de Marché en France」與程式表；noindex 頁、證據包沒有紀錄的頁不補。
gate（licenses.py 的 page_problems 第 5 項）擋「公開頁快照有程式表列卻沒有市場段落」；PAGE_NOTE 放行新標題行。
2026-11-24 全量量測 4 頁（bisoprolol、metoclopramide、rocuronium、salbutamol），補上；正文沒有跟新表矛盾的句子，沒有新查核紀錄。checker 前後都是 0、gate exit 0。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `fr-lic-20261201s-*` 216 筆、既有紀錄同 id 重發約 16 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。
- 部分收錄頁（證據包只存部分許可證、checker 不檢查的頁）：沒有保留語的全稱或寫死張數的狀態句一律改寫（用戶 2026-12-01 決定），新紀錄 `fr-lic-20261201p-*` 20 筆；「至少 N」這類保留句不動。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 已知用途頁「Statut commercial en France」列改由程式同步（2026-12-01）

用戶 2026-12-01 決定（照 ThTxGNN 第六輪 sync_known_row）：已知用途頁第二張概覽表另有一列「Statut commercial en France」，跟程式維護的「Statut de Marché en France」列同一句，但每週排程的 sync_market_rows 只認後者，這列一直停在舊張數。
- `scripts/sync_license_tables.py` 加 `sync_known_row`：照同頁「Statut de Marché en France」列的值同步；寫「voir « Statut de Marché en France » ci-dessus」（指向上列，diltiazem、rabeprazole）的不動。resync() 每次都跑（不看證據包），所以每週排程 sync_tables、build_license_snapshot.py 結尾都會同步。
- gate（`src/frtxgnn/regulatory/licenses.py` page_problems）加 `known_row_problems`：兩列不一致就擋。
- 2026-12-01 量測：有這列的頁 23 頁，不一致 5 頁（teriflunomide 13→14、betaxolol 1→7、tiagabine 1→3、sumatriptan 3→10、pilocarpine 1→2，全部有效），由程式同步、last_modified_at 改 2026-12-01；5 頁正文沒有寫死舊張數的句子，沒有新查核紀錄。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：813 個藥中 810 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 24 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 8 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：18 頁、新紀錄 18 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 83 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 fr、在地詞放在 keywords.json 的「fr」鍵、Google News hl=fr&gl=FR&ceid=FR:fr、同義詞語言「French as used in France」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「French as used in France」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：1160 個預測病名全部處理，收 664 個病名、1019 個詞，不收 123 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- 本站原本沒有新聞總覽頁，新增 docs/news.md（標題＝新聞頁的母頁，本站語言）。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 89 則、對到 17 則；新聞頁 藥物 52、適應症 8；關鍵字 1163 個（有預測藥物 1160、有原適應症藥物 28；太寬的詞 19 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地仿單（RCP）區塊：BDPM 的 4.1 Indications thérapeutiques 原文節錄（2026-12-25）

用戶 2026-12-25 決定（NlTxGNN 試點後推來的第二批，另一站是 ESTxGNN）：藥物頁差異化改做**在地資料**。
既有的作用機轉區塊取自**美國仿單**，各站逐字相同、反而加重跨站重複；法國核准的適應症是本站獨有的事實，
頁面原本沒有（快速總覽的原適應症格寫「Non renseignée dans les données locales」，BDPM 的 CIS 清單只有品名與狀態）。

### 架構（母 repo 共用、本站只放薄殼）

| 層 | 檔案 | 內容 |
|----|------|------|
| 共用 | 母 repo `.claude/local_smpc_lib.py`＋adapter `.claude/local_smpc_bdpm.py` → `tools/txgnn/.claude/`（sync_site_tools.py 同步） | 索引、取文件、切段、節錄、區塊產生、紀錄寫入、gate、CLI |
| 薄殼 | `scripts/build_local_smpc_reviews.py` | 只有一份 `CFG`：adapter 名（`bdpm`）、語言（fr）、段落字樣、從快照取哪個欄位當鍵、頁面文字 |

### 取哪一節：4.1 Indications thérapeutiques（不是 5.1）

頁面已經有一個取自美國仿單的作用機轉區塊，5.1 講的也是藥效學，加上去是重複；4.1 是「這個藥在法國核准治什麼」，
頁面上原本沒有，而且各國不一樣。**不翻譯**：原文本來就是法文，所以 2026-11-19 的「在地語言摘要＋英文原文」
與 `auto_translate`、譯文 gate 一律不跑，這條線也不相依 claude CLI。

### 來源、鍵與挑選規則

- 索引：`CIS_bdpm.txt`（15,884 列）＋`CIS_COMPO_bdpm.txt`（成分與 numéro de liaison，用來判單方／複方）。
- 內文：BDPM 產品頁 `https://base-donnees-publique.medicaments.gouv.fr/medicament/<CIS>/extrait`。
  **歐盟集中許可的藥品，BDPM 的 `/extrait` 不放 RCP 全文**，只在 `id="lien_indication_thera"` 連到 EMA 的
  法文產品資訊 PDF；adapter 就跟著 BDPM 自己指的那份走（同 Nl 試點：CBG 的索引也把集中許可的列指向 EMA 荷蘭文 PDF），
  出處與 regulator 改寫成「EMA — document lié depuis la BDPM de l'ANSM」，不說成 ANSM 發布的文件。
- 鍵：`snapshots/fr_licenses.json.gz` 的 `own`（CIS 代碼）→ `CIS_bdpm.txt` **完全比對**；對不到就列待查，
  **不做名稱比對**（母 CLAUDE.md「讀不到資料就停」）。
- 只用**單一活性成分**的品項（CIS_COMPO 的 numéro de liaison 只有一組）：複方的 4.1 講的是複方的適應症。
  候選排序：有效→AMM active→已上市→CIS（確定性的）。
- 節錄：照原文 1～4 句、不改寫、不跳句。本站在 CFG 另設三個選用參數（共用程式預設值不變、別站行為不變）：
  `min_len` 200、`min_page_len` 200（EMA 法文 PI 常在 4.1 的適應症小標後就換頁，第一頁只有小標）、
  `tail_heading_max` 80（節錄不要停在「下一個適應症小標」上，例「… (voir rubrique 5.1). / Polypose naso-sinusienne」）。
  EMA PDF 用 `pdftotext -layout`，Wingdings 的項目符號（U+F0A7 等私用區字元）換成「- 」。

### 紀錄與 gate

- 紀錄走既有的 `action: section`（id `fr-lsmpc-<日期>-<藥>-1`），由 `scripts/apply_drug_reviews.py` 套用。
  切段結果（整段 4.1 原文＋來源檔 sha256）存 `config/local_smpc_sections.json`，gate 用同一支節錄程式重切並重組整個區塊，跟紀錄與頁面逐字比。
- gate（`scripts/check_seo_docs.py` 最後一項，函式 `build_local_smpc_reviews.gate_errors`）四條：
  (1) 紀錄的 CIS 不在本藥快照的 `own` 裡就擋；(2) 區塊 ≠ 依紀錄的 url＋段落重算的結果就擋；
  (3) 公開頁沒有區塊也沒列待查就擋；(4) 同一頁兩個同名標題就擋。六種假資料實測都會擋
  （改編號、手改頁面、改紀錄 markdown、刪紀錄與區塊、插第二個標題、移走段落原文檔）。
- 查不到的進 `docs/_data/drug_reviews_uncertain.json`（source＝`local smpc`），`searched` 逐筆寫明試過哪些 CIS。

### 2026-12-25 結果

公開藥物頁 814：**新區塊 706（86.7%）**、**列待查 108**（706＋108＝814）。
待查原因：沒有單方品項（只有複方）95、快照沒有 CIS 代碼 10、找到的 RCP 沒有可用的 4.1 3。
鍵命中率：814 頁裡 804 頁有 CIS，800 頁（98.3%）至少一個 CIS 對得到 `CIS_bdpm.txt`。

驗證：全量跑不抽樣；另寫一支規則不同的獨立偵測全量掃（引文是否逐字在快取的原始文件的 4.1 段裡、CIS 是否屬本頁快照、
是否只引到小標、該有區塊卻沒有、列待查但其實切得出可用的 4.1，單方判定另用「CIS_COMPO 的相異成分名只有一個」這套不同規則）
→ 編號不屬本藥 0、沒區塊也沒待查 0、列待查但其實切得出 0；引文比對剩 2 筆（almitrine、ethinylestradiol）的差異
只是原文裡的控制碼 U+0085 被 `normalize_section` 的 `strip_ctrl` 去掉（Jekyll 讀 `_data/*.json` 會因控制碼整個建置失敗），
逐字比對去掉控制碼後 0 筆不符；只引到小標剩 3 筆都是誤中（本來就是逐條列出的適應症清單）。
`--verify` 對原始文件重新切段 706 筆不符 0（另清 15 份快取真的重新下載，也是 0）；抽樣讀 5 頁法文成品；
`scripts/check_seo_docs.py` exit 0；母目錄 `full_check.sh FRTxGNN` checker 0、skipped 0、row-status 0。

資料更新後：`SMPC_SLEEP=1.5 python3 scripts/build_local_smpc_reviews.py --cache <目錄>`（只補還沒有區塊、也還沒列待查的頁）→
`python3 scripts/apply_drug_reviews.py` → `python3 scripts/check_seo_docs.py`。
