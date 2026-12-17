# 에투(Fallout et tu) 한국어 번역

폴아웃 1을 폴아웃 2 엔진에서 즐기게 해 주는 모드 **Fallout et tu(Fo1in2)** 의 한국어 번역 데이터입니다.
기준 버전은 **EtTu 2.0.3911** 이며, 번역 파일만 배포합니다. 게임 EXE·엔진·글꼴은 들어 있지 않습니다.

## 필요한 것

| 준비물 | 설명 |
| --- | --- |
| 폴아웃 1, 폴아웃 2 | 두 게임의 정식 파일이 모두 필요합니다. |
| EtTu 2.0.3911 | [원본 모드](https://github.com/rotators/Fo1in2/releases/tag/v2.0.3911)를 먼저 설치합니다. 폴더 이름은 `Fallout1in2` 입니다. |
| 번역 ZIP | [릴리즈](https://github.com/munument1/Fallout2-EtTu-KR/releases/latest)에서 `Fallout2-EtTu-KR-native-beta7-data.zip` 을 받습니다. |
| 한국어 출력 엔진 | [Fallout2 Korean Text Engine](https://github.com/munument1/Fallout2-Korean-Text-Engine/releases/latest)의 `Fallout2-Korean-Native-Setup.exe` |

## 설치

1. 게임을 완전히 종료합니다. Steam 설치본도 그대로 쓸 수 있습니다.
2. 에투 원본 모드가 설치된 **`Fallout1in2` 폴더**에 번역 ZIP을 풉니다. `data\text\korean` 등이 생기면 됩니다.
3. `Fallout2-Korean-Native-Setup.exe` 를 실행하고 같은 `Fallout1in2` 폴더를 지정합니다. 한국어 언어 설정까지 자동으로 적용됩니다.
4. 평소 쓰던 실행기(또는 모드 런처)로 게임을 켭니다.

**순서가 중요합니다.** 번역 ZIP을 먼저 풀고, 그다음 설치기를 실행하세요.

## 설치 후 확인

- 메인 메뉴와 캐릭터 화면의 글자가 한글로 나오는지
- NPC 대화의 줄바꿈이 어색하지 않은지 (킬리언, 타이초, 탄디, 케니 등)
- 저장과 불러오기가 되는지

## 되돌리기

설치기는 바꾸는 원본 파일만 `korean_engine_backup_v2` 폴더에 백업합니다. 설치기를 다시 실행해 복구 기능을 쓰면 원래대로 돌아갑니다.
번역 ZIP은 게임 EXE, sfall DLL, 스크립트, CFG를 덮어쓰지 않으므로 `data\text\korean` 폴더를 지우면 번역만 빠집니다.

## 자주 묻는 문제

| 증상 | 확인할 것 |
| --- | --- |
| `Couldn't find/load text fonts` 오류 | `fallout2.cfg`의 `master_dat`, `critter_dat` 경로가 실제 DAT 위치와 맞는지 |
| 글자가 깨지거나 물음표로 나옴 | 설치기를 번역 ZIP을 푼 뒤에 실행했는지, 같은 폴더를 지정했는지 |
| 폴아웃 1 자료가 없다는 오류 | 에투 원본 설치 후 공식 UNDAT 도구로 폴아웃 1 원본 자료를 가져왔는지 |
| 일부 문구가 영어로 나옴 | 이슈로 알려 주세요. 맵 파일명, DOS 터미널 화면, 라틴어 기도문, 탄약 단위(mm), 개발용 항목은 일부러 번역하지 않았습니다. |

CE(Fission) 실행 파일은 이 안내의 범위가 아닙니다. [별도 저장소](https://github.com/munument1/Fallout2-Fission-CE-KR)를 참고하세요.

## 이번 버전에서 바뀐 것 (native-beta.7)

- **영어 원문과 줄 단위로 대조해 검수**했습니다. 오역, 누락, 방향·숫자가 뒤바뀐 곳, 아이디가 밀려 엉뚱한 대사가 붙은 곳을 대사 파일 전체에서 고쳤습니다.
- **홀로디스크 마커**(`**BEGIN-DISK**`, `**END-DISK**`)가 번역돼 있던 것을 영어로 되돌렸습니다.
- **용어를 전체에서 통일**했습니다: 대성당의 아이들, 라드스콜피온, 단결, 몰타의 매, 파 고 트레이더스, 서기, 기사, 급수탑, 사마엘 등. 대화창 키워드에도 반영했습니다.
- **띄어쓰기·오타·말줄임표·말투**를 번역 전체에서 일괄 정리했고, 주요 인물 NPC 대사는 한 번 더 읽고 다듬었습니다.
- 레코드 ID와 개수는 영어 원문과 같으며 기존 세이브는 영향을 받지 않습니다.

게임 안에서 모든 대화를 직접 확인한 것은 아닙니다. 어색한 줄을 발견하면 NPC 이름과 줄 번호를 이슈로 남겨 주세요.

## 직접 빌드하기

```shell
python tools/build_translation.py --output dist/korean-classic-data.zip
```

UTF-8로 저장된 일부 자막은 ZIP을 만들 때 CP949로 변환합니다. 표현할 수 없는 문자가 있으면 `?` 로 바꾸지 않고 빌드를 멈춥니다. 포함된 파일의 해시는 `translation-manifest.json` 에 기록됩니다.

## 더 보기

- [엔진 설치 상세 안내](docs/NEW_ENGINE_KO.md)
- [2.0 이행 내역](docs/ETTU_2_0_UPGRADE_KO.md)
- [구형 설치 방식과 크레디트](docs/LEGACY_INSTALLATION_KO.md)

원본 게임·원본 모드 파일은 포함하지 않습니다. 기존 번역자와 원본 모드·sfall·글꼴 제작자의 기여를 유지합니다.
