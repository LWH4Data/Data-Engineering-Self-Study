# 밑바닥부터 시작하는 딥러닝 2 실습 환경

1권 `DL_from_floor`와 같은 Python 및 패키지 버전을 사용하는 독립 프로젝트입니다.

- Python: 3.12.13
- NumPy: 2.5.2
- Matplotlib: 3.11.1
- pip: 25.0.1
- 가상환경: 이 폴더의 `.venv`
- 패키지 버전 고정: `uv.lock` (간접 의존성 포함)

## VS Code에서 작성하고 실행하기

`DL_from_floor_02.code-workspace`를 VS Code의 **파일 → 파일에서 작업 영역 열기**로 여세요.
이 작업 영역은 2권의 `.venv`를 기본 인터프리터로 사용합니다.
인터프리터를 이전에 직접 선택한 적이 있다면 **Python: Select Interpreter**에서 이 폴더의 `.venv/bin/python`을 선택하세요.

`main.py` 또는 직접 작성한 Python 파일을 열고 **Run Python File in Terminal**로 실행하거나,
F5를 눌러 **Python: 현재 실습 파일 실행** 구성으로 디버깅할 수 있습니다.
실습 파일은 `ch01/`, `ch02/` 등 원하는 폴더를 만들어 작성하세요.

## 터미널에서 실행하기

저장소 루트에서 이 실습 폴더로 이동합니다.

```sh
cd "DeepLearning/밑바닥부터 시작하는 딥러닝 2/DL_from_floor_02"
uv run --locked python main.py
```

직접 가상환경을 활성화해 실행할 수도 있습니다.

```sh
source .venv/bin/activate
python main.py
```

이후 직접 작성한 파일은 `uv run --locked python ch01/파일이름.py`처럼 실행합니다.

## 환경 다시 설치하기

이 폴더에서 다음을 실행하면 `uv.lock`에 고정된 버전으로 `.venv`를 복원합니다.

```sh
uv sync --locked
```

`requirements.txt`에는 1권과 같은 직접 의존성이 기록되어 있습니다.
간접 의존성까지 같은 버전으로 복원하려면 `uv sync --locked`를 사용하세요.
