# FG_N03 갈라진 줄기

FG-Thawcourse의 76×82타일 중부 수직 방입니다. 서쪽의 속껍질이 갈라지며 중앙 장대와 착지면을 드러냅니다. 나이테 너머에 빛과 유리 반사가 보이고, 하단에는 떨어지는 수흔과 굵은 뿌리가 모입니다.

|번호|입구 타일|방향|이웃|귀환 번호|
|---|---|---|---|---|
|0|(67,16)|오른쪽 위|FG_N04|0|
|1|(67,61)|오른쪽 아래|FG_N06|1|
|2|(8,62)|왼쪽 아래|FG_N02|0|

편집기 카메라는 (3,5), (3,37)이며 게임 TXT의 방 크기는 66×72, 카메라는 `-40,0|-40,640`입니다. WT 노트북 시험 모드의 N03·N05 가운데 출구를 통한 상부 온실·높은 가지·배수로 순환은 별도 동선입니다. FG로 통합할 때에는 양 끝 연결과 귀환 경로를 따로 검증해야 합니다.

## 두 PC에서 방 열기

Rained 2.5.1, Drizzle.Data-community 기본 카탈로그, Python 3.12, Pillow 13.0.0을 사용합니다. PowerShell에서 이 폴더로 이동한 후 각 PC의 경로를 사용하세요.

```powershell
python -m pip install -r requirements.txt
python prepare.py "D:\Rained\Drizzle.Data-community"
$r = "D:\Rained\Rained.Console.exe"
.\Open-N03.ps1 -RainedPath $r -Check
.\Open-N03.ps1 -RainedPath $r
```

Rained에서 편집하고 저장할 파일은 `editor/FG_N03.txt`입니다. `make_art.py`에 세 소품의 생성 입력이 있습니다. 준비 도구가 원본 PNG와 카탈로그 및 광원 마스크를 만듭니다. 생성식을 편집했다면 `python make_art.py` 실행 후 prepare.py를 다시 실행하세요. PNG를 직접 수정한 경우에는 생성식 재실행 전에 별도로 보관하세요.

## 재렌더

```powershell
$root = (Get-Location).Path
& $r --app-data "$root\work\app" --data "$root\work\data" --no-autoloads --render --threads 1 "$root\editor\FG_N03.txt"
python verify_render.py
```

검사 도구는 두 1400×800 게임용 렌더와 게임용 방 TXT를 검토본과 대조합니다. 정적 렌더에는 실시간 카메라 전환과 플레이가 포함되지 않습니다.
