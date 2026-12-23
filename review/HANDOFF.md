# Et Tu 한국어 번역 검수 인수인계

Claude Code 새 세션이 이 문서만 보고 이어갈 수 있게 정리한 메모입니다. 작업 브랜치는 `review/line-by-line`이고, **master 머지, PR, 릴리스, Nexus 업로드, 이슈 댓글은 저장소 주인이 직접 허락할 때만** 합니다.

## 목표

`Fallout1in2/data/text/korean/{dialog,game,cuts}`의 한국어 번역을 영어 원문과 한 줄씩 대조해서 오역, 누락, 직역투, 인물별 말투 섞임, 용어 불일치를 고칩니다. 묶음 단위로 이 브랜치에 커밋합니다.

## 끝난 것

| 커밋 | 내용 |
|---|---|
| `6e11a1b` | 1묶음: game/cuts 전체(g1~g4) 1,791줄 + 홀로디스크 마커 140곳 복구, 56개 파일 |
| `a79f65d` | 대사 시험 묶음: abel, adytownr, agatha, agathbed, airgrd, alan, alldogs, allnone, alya, amber, andrew 93줄 (airlock, alex는 고칠 것 없음) |
| d04 | genpala~heather 67개 파일 전체. `review/out/applied/d04_*.json` |
| d05 | hgencvan~kalnor 59개 파일 전체. `review/out/applied/d05_*.json` |
| d06 | kane~lenny 25개 파일 전체. `review/out/applied/d06_*.json` |
| d07 | lenore~michael 40개 파일 전체. `review/out/applied/d07_*.json` |
| d08 | michelle~nif2hint 전체(obj_dude는 끝까지 확인함). `review/out/applied/d08_*.json` |
| d09 | oddwall~rutger 전체. `review/out/applied/d09_*.json` |
| d10 | sally~tandi 전체. `review/out/applied/d10_*.json` |
| d11 | taylor~zark 전체. `review/out/applied/d11_*.json` |
| d12 | zax~zswsign 전체. `review/out/applied/d12_*.json` |
| d03 | demopeas~genmutan 86개 파일 전체. `review/out/applied/d03_*.json` |
| d02 | cally~demolex 68개 파일 전체, 375줄. `review/out/applied/d02_*.json` |
| d01 나머지 | aradesh~caleb 전부(butch, cabbot 포함) 196줄. 적용 목록은 `review/out/applied/d01_*.json` |

- **홀로디스크 마커**: 엔진(fallout2-ce `src/pipboy.cc`)이 `**END-PAR**`, `**END-DISK**`를 글자 그대로 비교합니다. 한국어판이 "단락 끝", "디스크 끝" 등으로 번역해 디스크가 제대로 끝나지 않았기 때문에 140곳을 영어로 되돌렸습니다. **이 두 마커는 절대 번역하지 마세요.**
- 눈에 띄는 수정 예: stat 214 6→3시간, pipboy 310 0600→0800, combat 200/201 기절/넘어짐이 뒤바뀜, pro_scen 44501 뜻 반대, proto 581 아이템과 대상 뒤바뀜, proto 620 `%d,%s` 순서에 맞게 어순 변경.
- 적용한 수정 목록은 `review/out/applied/*.json`에 있습니다 (file, id, old, new, kind, note, en).

## 이어서 할 곳

1. **대사(dialog) 검수**: d01~d12(대사 전체)는 끝났습니다. 남은 것은 아래 소유자 확인 항목과 전체 용어 일괄 정리입니다.
   - `review/out/unapplied/d03_draft.json`(127건)은 중간에 끊긴 작업이 남긴 초안입니다. **검증 안 됨, 적용 안 됨.** d03을 할 때 참고만 하세요.
2. **용어 일괄 정리** (아직 안 함, 조사 처리 필요):
   - (완료, 저장소 주인 확정) **대성당의 아이들**, **라드스콜피온**으로 전체 통일. 이전에 적힌 '방사능 전갈'은 폐기
   - 싸이코 → **사이코**
   - 신발장 → **사물함** (SETCOLER, GLWBOX)
   - 대사 속 워터칩 → **워터 칩**
   - 대사 속 캡 대신 쓰인 `$`, 달러 (~40줄, harold, garret, marcelle 등) → **캡**
3. **훑어보다 발견한 대사 문제**: justin 123/130 지불 문구 누락, chepslot 101 비용 누락, killian 134 오역과 106 오타 "있습니지", libcomp 104 "6 hours" 누락.

## 이미 정한 것

- 워터 칩(띄어 씀), 브라더후드(형제단 아님), caps → 캡
- 스탯·스킬 이름은 stat.msg, skill.msg 표기에 맞춰 skill/editor/perk/trait를 통일
- 크리처: 카차, 어미 데스클로, 라드스콜피온, 그린 보안관, 브라민
- Tin → 양철, Forcefield Emitter → 역장 방출기
- 설명문(You see 등)은 합쇼체, NPC는 인물별 말투 유지. 기준은 `review/BRIEF.md`

## 저장소 주인에게 물어볼 것 (정하지 않음)

- perk 105 "피해 범위 보너스"(Bonus Ranged Damage), perk 107 "빨라진 발사율"(Earlier Sequence)
- stat 117–123 / 217–223 Damage Threshold를 "최대 OO 데미지"로 둘지
- editor 처치 수 표기(킬 카운터, 학살 현황, 킬 카운트) 통일
- 모제르 / 마우저
- map 도시 폐허 / 유적, 신전 / 사원, worldmap 잔해 / 폐허
- Far Go Traders(확정: 파 고 트레이더스. 서기/기사/급수탑도 확정), Friendly Lending
- proto 545 "야."→"." 는 게임 안에서 확인 필요

## 영어 원문 가져오기

rotators/Fo1in2 태그 `v2.0.3911`. 파일과 ID가 한국어판과 정확히 일치합니다(.msg 678개, 42,566줄, cuts 61개).

```
git clone --depth 1 --branch v2.0.3911 --filter=blob:none --sparse https://github.com/rotators/Fo1in2 review/src/fo1in2
git -C review/src/fo1in2 sparse-checkout set Fallout2/Fallout1in2/mods/fo1_base/text/english
```

`review/src/`는 git에서 제외됩니다. 다른 곳에 받았다면 `ETTU_EN`에 `.../text/english` 경로를 넣으세요. 원문 파일명은 대소문자가 다를 수 있습니다(예: `PIPBOY.msg`). 도구는 대소문자 무시로 짝을 찾습니다.

## 도구 (`review/tools`, 저장소 루트에서 실행)

```
python review/tools/dump.py dialog/aradesh.msg      # EN/KR 나란히 보기
python review/tools/mkfix.py spec.tsv out.json       # file<TAB>id<TAB>kind<TAB>new → 수정 JSON (old는 현재 파일에서)
python review/tools/apply.py out.json                # 적용 (CP949로 저장)
python review/tools/validate.py                      # 끝에 "problems 0" 이어야 함
python tools/build_translation.py --output dist/x.zip  # 빌드 확인 (CI와 같음)
```

- `.msg`는 `{id}{sound}{text}` 형식, **CP949 + CRLF**. 중괄호를 텍스트에 넣지 마세요. `%d`, `%s` 개수와 순서가 원문과 같아야 합니다(validate가 검사).
- **주의**: `.gitattributes`의 eol 패턴이 소문자라서 cuts의 대문자 `.TXT`, `.SVE` 파일은 **LF**로 저장돼 있습니다. apply.py는 줄바꿈을 감지해서 그대로 둡니다. 다른 방법으로 고칠 때도 원래 줄바꿈을 유지하세요.
- `scan.py`는 기계적 검사(누락 ID, 미번역 등), `markers.py`는 마커 복구에 쓴 일회성 스크립트입니다.

## 커밋 방식

묶음 하나 = 커밋 하나. 메시지에 묶음 범위와 고친 줄 수. 커밋 전 `validate.py`와 빌드를 통과시키세요.


## 2차 다듬기 (주요 인물 NPC 대사 재독)
- 읽음: ARADESH MASTER OVER DECKER KILLIAN GIZMO LASHER MORPH MAXSON CABBOT JAIN HAROLD LARS HBETH RHOMBUS VREE TALUS MILES BUTCH RUTGER TANDI MARCELLE NICOLE LAURA KANE SET LOXLEY VIOLA DANE (NPC 대사만, 플레이어 선택지는 안 읽음)
- 안 읽음: 나머지 NPC 약 4,000줄, 플레이어 선택지 약 8,000줄. 띄어쓰기/표기는 전체 일괄 정리 완료.
- 사마엘(Sammael) 표기 확정. 키워드 줄은 용어 통일만 적용.

## 2차 다듬기 이어서 (2026-12-23, 브랜치 review/second-pass)
- EN/KR 대조로 나머지 NPC 대사와 플레이어 선택지를 dialog 알파벳 순으로 zark까지 읽고 고침. 적용 기록은 `review/out/applied/p2_*.json` (10202건, 같은 줄을 다시 고친 것 포함).
- **안 읽음(고칠 것)**: zax, zccrpdel, zidcegrl, zilocker, zislots, zswsign.
- **남은 일괄 정리**
  - 같은 파일에서 EN과 옛 KR이 똑같은 중복 줄에 수정 내용 퍼뜨리기 (obj_dude, viola 216/223 등. 읽을 때 중복 줄은 한 번만 봤음).
  - 용어 잔여: 터미널→단말기(codedisk, vree, pipboy), 입문자/신참→신병(maxson, baka), 배양 탱크/탱크→배양액 탱크(map, quests, scrname, worldmap, pro_scen, cheater), 대참사/아포칼립스 표기(viola, zark, 키워드 줄), 경비병→경비, 마스터 상인(merch1, merchrd1, scrname 698), 피프보이→핍보이.
  - 디스크 "이미 존재합니다" 안내문 통일(artifact, codedisk, diska, diskd, fevdisk, regdisk, secdisk, sopdisk, vreedisk 101).
  - 일괄 치환 뒤 조사 깨짐 확인, 띄어쓰기 잔여.
- 용어 결정: 단결(Unity), 신병(브라더후드 Initiate) / 입교자(대성당 Initiate), 장로, 하이 엘더, 서기장, 도둑 길드, 언더그라운드, 일반인/최상급 일반인, 순수 혈통 인간, 가축 몰이 막대, 풀즈, L.A. 본야드, 존 짐머만, 케일럽, 중위, 분수계, 죽은 자들의 전당, 스캐그, 거룩한 불꽃, 단말기, 모비드 박사, 어던, 모피어스 신부, 배양액 탱크.
- validate problems 0, 빌드 통과. 게임 안에서는 확인하지 않음.
