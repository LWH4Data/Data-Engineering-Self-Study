# 1. 어텐션의 구조
## 1-1. seq2seq의 문제점
- Seq2seq의 Encoder는 고정길이 벡터로 변환한다는 문제점이 있다.
  - 즉 입력되는 문장의 길이를 고려하지 않기 때문에 실제로는 필요한 정보가 누락될 수도 있다.

<br>

## 1-2. Encoder 개선
- Encoder 출력의 길이는 <strong>입력 문장의 길이</strong>에 따라 바꾸어주는 것이 좋다.
  - 즉 Decoder로 넘겨줌에 있어서 하나의 출력 $\bold h$로 넘겨주는 것이 아니라 계층의 은닉 상태 벡터 모두인 $\bold {hs}$를 넘겨주는 것이다.
- Encoder의 출력 $\bold {hs}$는 단어 수만큼의 벡터를 포함하고, 각각의 벡터 $\bold h$는 각 단어에 해당하는 벡터들의 집합이라고 볼 수 있다.

<br>

## 1-3. Decoder 개선 ①
- 입력과 출력의 여러 단어 중 <strong>어떤 단어끼리 서로 관련</strong>되어 있는가의 대응 관계를 seq2seq에 학습시키는 것이 핵심 아이디어이다.
- 문제는 Decoder에 입력된 단어와 대응 관계인 단어의 벡터를 $\bold{hs}$에서 골라낼 때이다.
  - 선택하는 작업(여러 대상으로부터 몇 개를 선택)은 미분할 수가 없기 때문이다.
- 하지만 아이디어를 하나를 선택하는 것이 아니라 모든 것에 대한 단어의 중요도(기여도)를 나타내는 <strong>가중치를 별도록 계산</strong>하게 하면 문제를 해결할 수 있다.
  - 각 단어의 가중치는 0.0 ~ 1.0 사이의 스칼라(단일 원소)이다.
  - 각 단어의 중요도를 나타내는 가중치 $\bold a$의 총합은 1이다.
- 결론적으로 각 단어의 가중치 $\bold a$와 각 단어의 벡터 $\bold{hs}$의 <strong>가중합(weighted sum)</strong>을 구하여 맥락 벡터($\bold c$)를 얻는다.
  - 가중합이기 때문에 결국 맥락벡터는 하나의 공간에 모든 벡터의 정보를 합하여 둔 것이라 볼 수 있다. (가장 유력한 단어가 맥락벡터에 가장 크게 영향을 준다).
- 구현된 코드는 ch08/attention_layer.py의 WeightSum 클래스에 있다.

```python
# 1. 가중합 구현
import numpy as np

# T: 시계열의 길이
# H: 은닉 상태의 벡터 원소 수
T, H = 5, 4

# Encoder가 출력하는 hs
hs = np.random.randn(T, H)

# Encoder가 출력하는 각 단어의 가중치
a = np.array([0.8, 0.1, 0.03, 0.05, 0.02])

# a를 5 x 4 행렬로 변환.
ar = a.reshape(5, 1).repeat(4, axis=1)
print(ar.shape)

t = hs * ar
print(t.shape)

# 전체를 계산한 뒤 마지막 맥락 계산을 위해 합.
c = np.sum(t, axis=0)
print(c.shape)
```

```python
# 2. 미니배치 처리용 가중합 구현
N, T, H = 10, 5, 4
hs = np.random.randn(N, T, H)
a = np.random.randn(N, T)
ar = a.reshape(N, T, 1).repeat(H, axis=2)
# ar = a.reshape(N, T, 1)  # 브로드캐스트를 사용하는 경우.

t = hs * ar
print(t.shape)

c = np.sum(t, axis=1)
print(c.shape)
```

<br>

## 1-4. Decoder 개선 ②
- 이전에 활용한 각 단어의 중요도를 나타내는 가중치 $\bold a$ 또한 데이터를 통한 학습으로 배운다.
- Decoder의 LSTM 계층의 은닉 상태를 $\bold h$라 한다.
  - 현재 목표는 $\bold h$가 $\bold hs$의 각 단어 벡터와 얼마나 비슷한지를 수치로 나타내는 것이다.
  - 많은 방법이 있지만 이번에는 <strong>내적</strong>을 활용한다.
  - 두 벡터 $\bold a=(a_1,a_2,\dots,a_n)$과 $\bold b=(b_1,b_2,\dots,b_n)$의 내적은 다음과 같다.
- 내적의 직관적인 의미는 두 벡터가 얼마나 <strong>같은 방향</strong>을 향하고 있는가이다.

$$\bold{a \cdot b}=a_1b_1+a_2b_2+\dots+a_nb_n$$

- 벡터의 내적을 통해 Encoder의 결과인 $\bold{hs}$와 LSTM의 값인 $\bold h$를 내적하여 각 단어 벡터와의 유사도 $\bold s$를 구한다.
  - $\bold s$는 정규화하기 이전의 값으로 score라고도 한다.
  - $\bold s$를 정규화하기 위해서 일반적으로 소프트맥스 함수를 적용한다.
  - 소프트맥스 함수를 이용하면 그 출력은 $\bold a$가 되고 각 원소는 0.0 ~ 1.0 사이으 값이 되며 모든 원소의 총합은 1이 된다.
- 현재 연산을 구현한 코드는 ch08/attention_layer.py의 AttentionWeight 클래스에 있다.

```python
import sys
sys.path.append('..')
from common.layers import Softmax
import numpy as np

N, T, H = 10, 5, 4
hs = np.random.randn(N, T, H)
h = np.random.randn(N, H)
hr = h.reshape(N, 1, H).repeat(T, axis=1)
# hr = h.reshape(N, 1, H)  # 브로드캐스트를 사용하는 경우

t = hs * hr
print(t.shape)

s = np.sum(t, axis=2)
print(s.shape)

softmax = Softmax()
a = softmax.forward(s)
print(a.shape)
```

<br>

## 1-5. Decoder 개선 ③
- 이때까지를 요약하면 다음과 같다.
  - Encoder가 원문 전체를 인코딩한 $\bold{hs}$와 이번 Decoder 스텝의 은닉 상태 $\bold h$를 내적한 뒤 Softmax를 적용하여, 원문의 각 단어를 얼마나 참고할지 나타내는 가중치 $\bold a$를 구한다. 이를 도서에서는 AttentionWeight 계층으로 구현하였다.
  - $\bold a$를 가중치로 $\bold{hs}$를 가중합하여 맥락 벡터 $\bold c$를 구한다. 이를 도서에서는 WeightSum 계층으로 구현하였다.
    - 앞에서는 $\bold{hs}$를 어느 단어에 주목할지 정하기 위해 사용했다면, 이번에는 주목한 단어의 정보를 꺼내 오기 위해 사용한다.
- 에턴션 계층을 구현한 코드는 ch08/attention_layer.py의 Attention 클래스에 있다.
- 구현된 Attention 계층은 LSTM 계층과 Affine 계층 사이에 삽입한다.
  - Affine 계층에는 기존과 마찬가지로 <strong>LSTM 계층</strong>의 은닉 상태 벡터를 전달하고 여기에 더하여 <strong>Attention 계층의 맥락 벡터</strong>까지 전달한다.
  - Time Attention 계층은 ch08/attention_layer.py의 TimeAttention 클래스에 있다.

<br><br>

# 2. 어텐션을 갖춘 seq2seq 구현
- 차례로 AttentionEncoder, AttentionDecoder, AttentionSeq2Seq를 구현한다.

<br>

## 2-1. Encoder 구현
- 모든 은닉 상태를 반환하도록 구현한다.
- 앞장의 Encoder를 상속받아 구현하며 실제 코드는 ch08/attention_seq2seq.py의 AttentionEncoder 클래스이다.

<br>

## 2-2. Decoder 구현
- 구현된 코드는 ch08/attention_seq2seq.py의 AttentionDecoder 클래스이다.

<br>

## 2-3. seq2seq 구현
- 앞 장의 Seq2seq와 거의 동일하기 때문에 상속을 받아 구현한다.
  - 구현된 코드는 ch08/attention_seq2seq.py의 AttentionSeq2seq 클래스이다.

<br><br>

# 3. 어텐션 평가
- 번역용 데이터 중에는 크기가 적당한 것이 없어 날짜 형식을 변경하는 문제에 테스트를 해본다.

<br>

## 3-1. 날짜 형식 변환 문제
- 날짜 데이터에는 다양한 변형이 존재하며 변환 규칙 또한 나름 복잡하다.
- 문제의 입력(질문)과 출력(답변) 사이에 알기 쉬운 대응 관계가 있다.
- 데이터는 dataset/date.txt에 받아서 활용하면 된다.

<br>

## 3-2. 어텐션을 갖춘 seq2seq의 학습
- 학습 코드는 ch08/train.py에 있다.

<br>

## 3-3. 어텐션 시각화
- Attention 계층은 각 시각의 어텐션 가중치를 인스턴스 변수로 보관하고 있기 때문에 시각화하기 좋다.
  - 도서의 구현에서는 Time Attention 계층에 있는 attention_weights에 각 시각의 어텐션 가중치가 있다.
  - 코드는 ch01/visualize_attention.py에 있다.

<br><br>

# 4. 어텐션에 관한 남은 이야기
## 4-1. 양방향 RNN
- 기존 방식은 단방향이기 때문에 한쪽 방향의 정보만 담게 된다는 특징이 있다.
- 위와 같은 문제를 해결하기 위해 양방향 RNN을 사용할 수 있다.
  - 기존의 LSTM 계층은 두고 역방향으로 처리하는 LSTM 계층을 추가한다. (단순 연결 외에도 합하거나 평균내는 방법도 가능하다).
    - 이렇게하면 좌와 우 양쪽 방향으로 정보를 집약할 수 있으며 균형 잡힌 정보가 인코딩된다.
  - 역방향 LSTM 계층을 추가할 때엔는 단어의 순서를 조정하면 된다.
- 구현된 코드는 common/time_layers.py의 TimeBiLSTM이다.

<br>

## 4-2. Attention 계층 사용 방법
- Attention 계층을 모듈화하고 위치는 유동적으로 정할 수 있다.
- 실제로 어떤 위치가 최종 정확도에 어떤 영향을 주는지는 해보지 않으면 모른다.

<br>

## 4-3. seq2seq 심층화와 skip 연결
- 모델의 표현력을 높이는 방식 중 하나는 RNN 계층(LSTM 계층)을 더 깊게 쌓는 방법이다.
  - Attention을 갖춘 seq2seq도 다르지 않다.
- Encoder와 Decoder에는 같은 층수의 LSTM 계층을 이용하는 것이 일반적이다.
  - Attention 계층의 사용법에는 여러 변형이 있을 수 있다.
- 층을 깊게 할 때 사용되는 중요한 기법 중에는 skip 연결(skip connection)이 있다.
  - 잔차 연결(residual connection) 혹은 숏컷(short-cut)이라고도 한다.
  - skip 연결은 건너뛰는 계층의 값을 더한다. 더하는 이유는 덧셈은 역전파 시에 기울기를 그대로 흘려보내기 때문에 층이 깊어져도 기울기가 소실되지 않기 때문이다.
- RNN 계층의 역전파에서 시간 방향으로의 기울기 소실은 LSTM과 GRU 등의 게이트가 달린 RNN으로 대응한다.
  - RNN의 깊이 방향의 기울기 소실은 skip connection이 효과적이다.

<br><br>

# 5. 어텐션 응용
## 5-1. 구글 신경망 기계 번역(GNMT)
- 구글의 신경망 기계 번역(Google Neural Machine Translation, GNMT)에 대한 내용이 주임으로 p376을 읽어보면 된다.

<br>

## 5-2. 트랜스포머
- RNN은 결국 시간 방향이기 때문에 병렬 연산에 한계가 있으며 이로 인해 GPU를 사용하는데 병목이 있다는 문제가 있다.
- 위와 같은 문제를 해결하고자 한 것이 Attention is all you need 논문에서 제안된 Transformer이다.
- 트랜스포머는 어텐션으로 구성되며 그중 셀프어텐션(Self-Attention)이라는 기술이 핵심이다.
  - 시계열 데이터를 대상으로 한 어텐션으로 하나의 시계열 데이터 내에서 각 원소가 다른 원소들과 어떻게 관련되는지를 살펴보는 것이 취지이다.
- 도서에서 다룬 Time Attention 계층은 서로 다른 두 시계열 데이터가 입력된다.
  - 반면 Self-Attention 계층은 두 입력이 모두 하나의 시계열 데이터로부터 나온다.
  - 이렇게 하면 하나의 시계열 데이터 내에서 원소 간 대응 관계가 구해진다.
- Encoder와 Decoder에 모두 Self-Attention이 사용되며, Encoder는 원문 단어끼리, Decoder는 번역문 단어끼리 서로 참고한다.
  - 이후 Decoder는 별도의 Attention 계층(Cross-Attention)을 통해 Encoder의 출력 $\bold{hs}$를 참고한다. 이는 앞에서 다룬 Seq2Seq의 Attention과 같은 역할이다.

<br>

## 5-3. 뉴럴 튜링 머신(NTM)
- 일반적인 신경망은 나부 상태를 활용해 시계열 데이터를 기억하지만 내부 상태는 길이가 고정이라 저장할 수 있는 정보량이 제한적이라는 한계가 있다.
  - 위의 문제를 해결하기 위해 RNN 외부에 기억 장치(메모리)를 두고 필요한 정보를 적절히 기록하는 방법을 활용한다.
- 위의 관점에서 Attention을 통해 Encoder는 필요한 정보를 메모리에 쓰고, Decoder는 메모리로부터 필요한 정보를 읽어들인다고 해석할 수 있다.
  - 뉴럴 튜닝 머신(Neural Tuning Machine, NTM) 또한 RNN의 외부에 정보 저장용 메모리 기능을 배치하고 활용하는 방법 중 하나이다.
- NTM은 중앙의 컨트롤러 모듈이 정보를 처리한다.
  - 차례차레 흘러 들어오는 0 혹은 1 데이터를 처리하여 새로운 데이터를 출력한다.
  - 이때 메모리에 필요한 정보를 기록하고 활용한다.
  - 또한 메모리 조작을 미분 가능한 계산으로 구축하여 메모리 조작 순서오 데이터부터 학습이 가능하다.
- NTM에서 Write Head 게층은 LSTM 계층의 은익 상태를 받아 필요한 정보를 메모리에 쓴다. 이후 Read Head 계층읜 메모리로부터 중요한 정보를 읽어 다음 시각의 LSTM 계층에 전달한다.
  - 데이터를 읽거나 쓸 때에는 데이터를 선택해야하는데 선택 작업 자체는 미분이 불가능하기 때문에 모든 데이터를 선택하고 가중치를 활용한다. 이를 통해 선택한다라는 작업을 비분 가능한 계산으로 대체가 가능하다. (Attention과 동일).
- NTM은 컴퓨터의 메모리 조작을 모방하기위해 2개의 Attention을 이용한다.
  - 하나는 콘텐츠 기반 어텐션이고, 다른 하나는 위치 기반 어텐션이다.
    - 콘텐츠 기반 어텐션은 지금까지 본 것과 동일하며 입력으로 주어진 어느 벡터(query vector)와 비슷한 벡터를 메모리에서 찾아내는 용도이다.
    - 위치 기반 어텐션은 이전 시각에서 주목한 메모리의 위치(각 위치의 가중치)를 기준으로 그 전후로 이동하는 용도로 사용된다.