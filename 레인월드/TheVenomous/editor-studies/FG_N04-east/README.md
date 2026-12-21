# FG_N04 · 동쪽 온실

The Venomous의 매달린 종묘상 한 방을 위한 독립 Rained 편집 패키지입니다. 두 번째 카메라의 동쪽 처마에 가까운 뿌리를 드리우고, 그 뒤 온실 골조의 윤곽만 빗안개 속에서 약하게 보이도록 했습니다. 기존 캠페인 폴더에 덮어쓰지 않아도 편집할 수 있습니다.

## 두 PC에서 열기

각 PC에 Rained 2.5.1, 호환 Drizzle.Data-community 기본 카탈로그, Python 3.12를 준비합니다. 이 폴더로 이동한 PowerShell에서 실행합니다. 경로는 각 PC에서 보유한 기본 카탈로그와 실행 파일 위치로 지정합니다.

```powershell
python -m pip install -r requirements.txt
python prepare.py "D:\Rained\Drizzle.Data-community"
.\Open-N04.ps1 -RainedPath "D:\Rained\Rained.Console.exe" -Check
.\Open-N04.ps1 -RainedPath "D:\Rained\Rained.Console.exe"
```

준비 도구는 제공한 카탈로그를 읽어 이 폴더의 `work/data`에 필요한 항목을 복사합니다. 깨끗한 체크아웃에서 기본 카탈로그를 넣어 검증했습니다. 최초 실행에서 직접 제작한 원근 골조·뒤쪽 종묘판·중앙 종묘판·서쪽 뿌리·둑 식생·동쪽 갈래뿌리의 편집용 PNG 여섯 장과 카탈로그를 생성합니다. 외부 그림을 다운로드하거나 게임 폴더를 수정하는 단계는 없습니다.

## 무엇을 편집하는지

- 방을 Rained에서 열고 저장할 대상은 `editor/FG_N04.txt`입니다. 광원 PNG는 처음 준비할 때 같은 폴더에 생성됩니다. 방 프레이밍은 편집기 좌표 (1,12)와 (25,5)입니다.
- 다른 PC에 소품 수정을 전할 때는 `make_art.py`의 해당 레이어를 수정해 커밋합니다. 이후 `python make_art.py`, `python prepare.py "<기본 카탈로그>"` 순서로 자산을 갱신합니다. PNG를 직접 고친 경우에도 prepare.py는 기존 여섯 PNG를 유지합니다. make_art.py를 직접 실행하면 생성식으로 덮어쓰므로 수작업 변경은 별도로 보관하세요.
- `build.lua`는 원래 지형과 소품 배치를 재구성하는 소스입니다. 일반 편집과 재열기에는 실행할 필요가 없습니다. 재생성할 때는 출력 폴더를 따로 지정해 기존 수정을 보존하세요.
- 방에서 서쪽은 0번 FG_N03, 동쪽은 1번 FG_N05 출구입니다. 이 패키지는 인접 방, 월드 연결표, 팔레트·먹이 설정, 세이브 또는 설치 파일을 포함하지 않습니다.

## 게임용 카메라 재렌더

```powershell
$root = (Get-Location).Path
& "D:\Rained\Rained.Console.exe" --app-data "$root\work\app" --data "$root\work\data" --no-autoloads --render --threads 1 "$root\editor\FG_N04.txt"
python verify_render.py
```

두 1400×800 렌더와 게임용 방 TXT는 `work/data/Levels`에 생성됩니다. 검사 도구는 두 카메라의 디코딩된 RGBA 픽셀 및 게임용 방 정의를 검토본과 대조합니다. 원본을 편집한 뒤에는 해시가 달라질 수 있습니다. 정적 렌더와 편집기 검사를 대상으로 하며 실시간 플레이 판정은 별도입니다.

