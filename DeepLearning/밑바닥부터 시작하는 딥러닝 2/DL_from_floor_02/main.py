"""실습 환경 실행 확인. 이 파일을 수정하거나 챕터별 실습 파일을 추가하세요."""

import numpy as np


def main():
    x = np.array([1.0, 2.0, 3.0])
    print("NumPy 버전:", np.__version__)
    print("배열:", x)
    print("합계:", x.sum())


if __name__ == "__main__":
    main()
