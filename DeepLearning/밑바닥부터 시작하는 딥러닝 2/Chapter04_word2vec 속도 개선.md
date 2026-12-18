# 1. word2vec 개선 ①
- 기존 CBOW는 어휘 수가 늘어날 수록 입력층과 출력층의 뉴런 수 또한 동일하게 증가하기 때문에 계산에 많은 시간이 소요된다.
  - 입력층의 원핫 표현과 가중치 행렬 $\bold W_{in}$의 곱 계산.
  - 은닉층과 가중치 행렬 $\bold W_{out}$의 곱 및 Softmax 계층의 계산.
- 입력층의 문제는 <strong>Embedding 계층</strong>을 통해, 출력층의 문제는 <strong>네거티브 샘플링</strong>을 통해 개선한다.

<br>

## 1-1. Embedding 계층
- 결국 입력층에 MatMul 계층을 통해 가중치를 곱하는 것은 결과적으로 단지 <strong>행렬의 특정 행을 추출</strong>하는 것으로 볼 수 있다.
  - 즉 MatMul을 통해 굳이 전체를 곱할 필요가 없다.
- 따라서 가중치 매개변수로부터 단어 ID에 해당하는 행(벡터)을 추출하는 계층을 만들며 이것이 Embedding 계층이다.
- 자연어 처리 분야에서 단어의 <strong>밀집벡터 표현</strong>을 <strong>단어 임베딩</strong> 혹은 <strong>단어의 분산 표현(distributed representation)</strong>이라 한다.
  - 통계 기반 기법으로 얻은 단어 벡터는 distributional representation이라 한다.
  - 추론 기반 기법으로 얻은 단어 벡터는 distributed representation이라 한다.

<br>

## 1-2. Embedding 계층 구현
- 원하는 행을 <strong>인덱스</strong>로 추출하기면 하면 된다.
- Embedding 계층의 구현은 common/layers.py에 있다.
- 결국 순전파와 역전파 모두 특정 행에 연산을 가하는 것이다. (p155)
  - 행 번호(idx)와 기울기 (dout)를 따로 저장한 후에 이 정보로부터 가중치(W)의 특정 행만 갱신할 수 있다.
  - 역전파의 경우 idx가 중복되는 경우가 있다. 이때 그대로 업데이트를하면 덮어쓰기가 되기 때문에 <strong>덧셈</strong>을 해야한다.

<br><br>

# 2. word2vec 개선 ②
- Softmax 대신 네거티브 샘플링을 이용하면 어휘가 아무리 많아져도 계산량을 낮은 수준에서 일정하게 억제할 수 있다.

<br>

## 2-1. 은닉층 이후 계산의 문제점
- 은닉층 이후에 계산이 오래 걸리는 곳은 다음 두 부분이다.
  - 은닉층의 뉴런과 가중치 행렬($W_{\text {out}}$)의 곱
  - Softmax 계층의 계산
    - 이는 Softmax 함수의 수식을 보면 더 쉽게 이해할 수 있다.

$$y_k=\frac{\exp(s_k)}{\sum^{\text {big number}}_{i=1}\exp (s_i)}$$

<br>

## 2-2. 다중 분류에서 이진 분류로
- 네거티브 샘플링의 핵심 아이디어는 다중 분류(multi-class classification)를 <strong>이진 분류로 근사</strong>하는 것이다.
- 네거티브 샘플링은 전체 단어의 확률을 구하는 대신, <strong>정답 1개는 1</strong>로, 무작위로 뽑은 <strong>오답 k개는 0</strong>으로 <strong>이진 분류</strong>하도록 학습해서 스텝당 계산량을 어휘 수와 무관하게 k+1번으로 줄이는 방법이다.

<br>

## 2-3. 시그모이드 함수와 교차 엔트로피 오차
- 이진 분류 문제를 신경망으로 풀려면 점수에 <strong>시그모이드 함수</strong>를 적용해 확률로 변환한 뒤, 손실을 구할 때에는 손실 함수로 <strong>교차 엔트로피 오차</strong>를 사용한다.
  - 다중 분류의 경우 점수를 변환할 때에 <strong>소프트맥스 함수</strong>를 사용한다.
- 시그모이드 함수의 식은 다음과 같다.

$$y=\frac{1}{1+\exp(-x)}$$

- 교차 엔트로피의 식은 다음과 같다.
  - $y$: 시그모이드 함수의 출력.
  - $t$: 정답 레이블

$$L=-(t\log y +(1-t)\log (1-y))$$

<br>

## 2-4. 다중 분류에서 이진 분류로 (구현)
- 전체 흐름은 Embedding 계층을 지나온 값을 정답 단어와 내적을 한 뒤 정답 레이블을 통해 손실을 계산하는 것이다. (p165)
- 구현된 코드는 ch04/negative_sampling_layer.py에 있다.

<br>

## 2-5. 네거티브 샘플링
- 다중 분류 문제를 이진 분류로 다루기 위해서는 정답과 오답  각각에 대해 분류할 수 있어야 하며 이를 위해 <strong>긍정적 예</strong>와 <strong>부정적 예</strong>를 모두 대상으로 문제를 생각해야 한다.
- 단, 이떄 모든 부정적인 예를 학습하는 것이 아니라 적은 수의 부정적인 예를 <strong>샘플링</strong>해 사용하며 이를 <strong>네거티브 샘플링</strong>이라 한다.
  - 즉 긍정적 예와 샘플링된 부정적 예 몇 개의 손실을 더한 값을 최종 손실로 한다.
  - 전체 구조도는 p170
- Sigmoid with Loss 계층에 정답 레이블은 1로, 부정적 예의 경우 0으로 한다.

<br>

## 2-6. 네거티브 샘플링의 샘플링 기법
- 네거티브 샘플링을 할 때에는 무작위로 하는 것보다 <strong>말뭉치의 단어 빈도</strong>를 기준으로 샘플링을 하는 것이 더 좋다.
  - 이를 위해 말뭉치에서 각 단어의 출현 횟수를 구해 <strong>확률분포</strong>로 나타낸 뒤 이 확률분포대로 단어를 샘플링한다.
  - 이를 통해 자주 등장하는 단어는 선택될 가능성이 높아지고 반대로 희소한 단어는 선택되기 어려워진다.

```python
# 1. 확률분포에 따라 샘플링하는 코드.
import numpy as np

# 0에서 9까지의 숫자 중 하나를 무작위로 샘플링
np.random.choice(10)
np.random.choice(10)

# words에서 하나만 무작위로 샘플링.
words = ['you', 'say', 'goodbye', 'I', 'hello', '.']
np.random.choice(words)

# 5개만 무작위로 샘플링(중복 있음)\
np.random.choice(words, size=5)

# 5개만 무작위로 샘플링(중복 없음)
np.random.choice(words, size=5, replace=False)

# 확률분포에 따라 샘플링
p = [0.5, 0.1, 0.05, 0.2, 0.05, 0.1]
np.random.choice(words, p=p)
```

- 단, word2vec의 네거티브 샘플링에서는 확률분포에 0.75를 제곱할 것은 권한다.
  - 0.75를 제곱하는 이유는 언래 확률이 낮은 단어의 확률을 살짝 올릴 수 있기 때문이다.
    - 이론적으로 0.75가 의미가 있는 값은 아니며 임의의 값이다.
  - $P(w_i)$: $i$번째 단어의 확률을 의미한다.
  - $\sum^n_jP(w_j)$: 확률분포의 총합은 1이 되어야 함.
- 0.75를 제곱하고 네거티브 샘플링을 하는 코드는 ch04/negative_sampling_layer.py의 UnigramSampler 클래스에 있다.
  - 하나의 단어를 대상으로 하기에 UnigramSampler라는 이름을 사용하였다.

$$P(w_i)=\frac{P(w_i)^{0.75}}{\sum^n_jP(w_j)^{0.75}}$$

<br>

## 2-7 네거티브 샘플링 구현
- 구현된 코드는 ch04/negative_sampling_layer.py의 NegativeSamplingLoss에 있다.

<br><br>

# 3. 개선판 word2vec 학습
## 3-1. CBOW 모델 구현
- 앞장에서 구현한 CBOW 모델에 Embedding 계층과 Negative Sampling Loss 계층을 적용한다.
- 구현된 코드는 ch04/cbow.py에 있다.

<br>

## 3-2. CBOW 모델 학습 코드
- 신경망 학습을 수행하는 코드는 ch04/train.py에 있다.

<br>

## 3-3. CBOW 모델 평가
- 학습한 단어의 분산 표현을 평가한다. most_similar() 메서드를 활용하며 코드는 ch04/eval.py에 있다.
- word2vec으로 얻은 단어의 분산 표현은 비슷한 단어를 가까이 모으는 것 뿐만아니라 더 복잡한 패턴도 학습하는 것으로 알려져 있다.
- word2vec의 단어 분산 표현을 사용하면 유추 문제를 벡터의 덧셈과 뺄셈으로 풀 수 있다.
  - 이를 구현한 함수는 common/util.py의 analogy()이다.

<br><br>

# 4. word2vec 남은 주제
## 4-1. word2vec을 사용한 애플리케이션의 예
- 자연어 처리 분야에서 단어의 분산 표현이 중요한 이유는 <strong>전이 학습(transfer learning)</strong> 때문이다.
  - 전이 학습은 한 분야에서 배운 지식을 다른 분야에도 적용하는 기술이다.
- 자연어 문제를 풀 때 word2vec의 단어 분산 표현을 처음부터 학습하는 일은 거의 없으며 먼저 작업이 끝난 word2vec을 가져다 사용하는 것이 일반적이다.
- 단어의 분산 표현은 단어를 <strong>고정 길이 벡터</strong>로 변환해 준다는 장점도 지닌다.
  - 이는 자연어를 벡터로 변환할 수 있어 <strong>일반적인 머신러닝 기법(신경망이나 SVM 등)</strong>을 적용할 수 있기 때문에 중요하다.
- 즉 일반적으로는 미리 학습된 word2vec을 가져와서 사용한다는 것이다.

<br>

## 4-2. 단어 벡터 평가 방법
- 단어 분산 표현을 만드는 것과 이를 애플리케이션에 이용하는 것은 다르기에 분리해서 평가를 진행해야 한다.
  - 이때 자주 사용되는 평가 지표는 <strong>유사성</strong>이나 <strong>유추 문제</strong>이다.
- <strong>유사성 평가</strong>는 사람이 작성한 단어 유사도를 검증 세트를 사용해 평가하는 것이다.
- <strong>유추 문제</strong>는 "king : queen = man: ?"과 같이 실제 유추 문제를 출제하여 정답을 통해 단어 분산 표현의 우수성을 측정한다.
- 단, 유추 문제에 의한 평가가 높다고 해서 애플리케이션에서도 반드시 좋은 결과가 나온다는 보장은 없다.