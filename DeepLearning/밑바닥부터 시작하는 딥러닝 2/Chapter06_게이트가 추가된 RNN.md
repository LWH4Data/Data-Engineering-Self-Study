# 0. 개요
- RNN은 순환 경로를 포함해 과거의 정보를 기억할 수 있다. 하지만 성능이 좋지 못한 문제가 있다.
  - 성능이 좋지 못한 이유는 시계열 데이터에서 시간적으로 멀리 떨어진 <strong>장기(long term) 의존 관계</strong>를 잘 학습할 수 없기 때문이다.
- 일반적으로는 LSTM이나 GRU 계층을 주로 사용한다.
  - LSTM이나 GRU에는 <strong>게이트(gate)</strong>라는 구조가 있어 시계열 데이터의 장기 의존 관계를 학습할 수 있다.

<br><br>

# 1. RNN의 문제점
- RNN은 BPTT에서 기울기 소실 혹은 기울기 폭발로 인해 시계열 데이터의 <strong>장기 의존 관계</strong>를 학습하기 어렵다는 문제가 있다.

<br>

## 1-1. RNN 복습
- RNN 계층은 시계열 데이터인 $\bold x_t$를 입력하면 $\bold h_t$를 출력한다. 
  - $\bold h_t$는 RNN 계층의 은닉 상태라고 하며 과거 정보를 저장한다.

<br>

## 1-2. 기울기 소실 또는 기울기 폭발
- RNN은 과거 방향으로 의미 있는 기울기를 전달하여 시간 방향의 의존 관계를 학습한다.
- 하지만 학습 해야할 정답 레이블이 현제 위치보다 멀리 있다면 기울기를 업데이트 하는 과정에서 소실되거나 폭발할 수 있다.
  - 이 경우 가중치 매개변수가 갱신이 안되고 장기 의존 관계를 학습할 수가 없게 된다.

<br>

## 1-3. 기울기 소실과 기울기 폭발의 원인
- RNN에서는 기울기가 역전파에서 $\text{tanh}$ 노드를 지날 때마다 작아진다.
  - ReLU는 역전파시에 입력 $x$가 0 이상이면 그대로 하류로 흘러보내기 때문에 기울기가 작아지지 않아 이런 문제를 완화할 수 있다.
- MatMul 게층의 경우 역전파를 거듭하면 기울기 폭발(exploding gradients)이나 기울기 소실이 발생한다.
  - tanh와 MatMul을 반복하는 방법도 있는 것 같은데 이 방법보다 LSTM이나 GRU가 더 나은 듯하다.
  - MatMul의 역전파를 통해 기울기 폭발을 실험하는 코드는 ch06/rnn_gradient_graph.py에 있다.
  - 기울기 폭발의 경우 결국 오버플로를 일으켜 NaN(Not a Number)가 발생한다.
- 기울기가 폭발하거나 소실하는 것은 $\bold {Wh}$를 $\bold T$번 반복해서 곱하기 때문이다.
  - 만약 $\bold {Wh}$가 스칼라라면 1보다 크면 지수적 증가, 1보다 작으면 지수적으로 감소한다.
- $\bold {Wh}$가 행렬인 경우 <strong>행렬의 특잇값</strong>이 척도가 된다.
  - 행렬의 특잇값이란 데이터가 얼마나 퍼져있는지를 의미한다.
  - 특잇값의 최댓값이 1보다 크면 지수적으로 증가하고, 1보다 작으면 지수적으로 감소할 가능성이 크다.

<br>

## 1-4. 기울기 폭발 대책
- 기울기 폭발의 대책으로 전통적인 기법으로는 <strong>기울기 클리핑(gradients clipping)</strong>이 있다.
  - 기울기 클리핑의 슈도 코드는 아래와 같다.
  - $\hat g$: 모든 매개변수에 대한 기울기를 하나로 처리한다고 가정함.
- 식이 의미하는 것은 기울기가 특정 <strong>임곗값을 초과</strong>하면 기울기를 수정하는 것이며 이를 기울기 클리핑이라 한다.

$$\text{if} \; \lVert \hat g \rVert \ge threshold: \\
\hat g=\frac{threshold}{\lVert \hat g \rVert}\hat g$$

- 기울기 클리핑을 구현한 코드는 ch06/clip_grads.py에 있다.

<br><br>

# 2. 기울기 소실과 LSTM
- RNN의 기울기 소실 문제를 해결하려면 RNN의 아키텍트를 수정해야하며 이를 위해 등장한 개념이 <strong>게이트가 추가된 RNN</strong>이다.
- 게이트가 추가된 RNN은 많지만 대표적인 것들이 LSTM과 GRU이다.

<br>

## 2-1. LSTM의 인터페이스
- LSTM과 RNN의 차이는 LSTM은 <strong>기억 셀(memory cell)</strong> $\bold c$가 존재한다.
  - 기억 셀은 LSTM 전용의 기억 메커니즘이다.
- 기억 셀의 특징은 <strong>LSTM 계층 내</strong>에서만 완결되고 다른 계층으로는 출력하지 않는다.
  - 반면 LSTM의 은닉 상태 $\bold h$는 RNN 계층과 마찬가지로 다른 계층으로 출력된다.

<br>

## 2-2. LSTM 계층 조립하기
- LSTM의 기억 셀 $\bold c_t$에는 시각 $t$에서의 LSTM의 기억이 저장되어 있다.
  - 과거부터 시각 $t$까지에 필요한 모든 정보가 저장돼 있다고 가정한다.
- LSTM은 필요한 기억을 모두 간직한 $\bold c_t$를 기반으로 은닉 상태 $\bold h_t$를 출력한다.
  - 출력되는 $\bold h_t$는 기억 셀의 값을 tanh 함수로 변환한 값이다. (정확히는 출력 게이트가 포함된다).
- 기억 셀 $\bold c_t$는 입력$(\bold c_{t-1}, \bold h_{t-1}, \bold x)$으로부터 어떤 계산을 수행하여 구할 수 있다.
  - 핵심은 $\bold c_t$를 사용해 은닉 상태 $\bold h_t$를 계산한다는 것이다.
  - 이 계산은 $\bold h_t=\tanh(\bold c_t)$로 나타낼 수 있다.
    - 이는 $\bold c_t$의 각 요소에 $\tanh$ 함수를 적용한다는 의미이다.
- 게이트는 데이터의 흐름을 제어한다.
  - LSTM은 게이트를 열기/닫기 외에도 어느 정도 열지 조절할 수도 있다.
  - 어느 정도 열지를 <strong>열림 상태(openness)</strong>라고 부른다.
  - 게이트의 열림 상태는 <strong>0.0 ~ 1.0 사이의 실수</strong>로 나타낸다.
- 중요한 점은 게이트를 얼마나 열까 또한 데이터로부터 <strong>학습</strong>한다.
  - 게이트는 게이트의 열림 상태를 제어하기 위해 <strong>전용 가중치 매개변수</strong>를 이용하며, 이 가중치 매개변수는 <strong>학습 데이터</strong>로부터 갱신된다.
  - 게이트 열림 상태를 구할 때는 Sigmoid 함수를 사용한다.
    - Sigmoid 함수의 출력이 0.0 ~ 1.0 사이의 실수이기 때문이다.

<br>

## 2-3. output 게이트
- $\tanh (\bold c_t)$에 <strong>게이트</strong>가 가하는 것은 각 원소에 대해 해당 원소가 <strong>다음 시각의 은닉 상태에 얼마나 중요한가</strong>를 조절한다.
- output 게이트는 게이트들 중 $\bold h_t$의 출력을 담당하기 때문에 output 게이트라 부른다.
- output 게이트의 열림 상태(얼마나 흘려보낼지)는 입력 $\bold x_t$와 이전 상태 $\bold h_{t-1}$로부터 구한다. 계산식은 아래와 같다.
  - $\bold o$: output의 첫 글자를 따와 게이트를 표현한 것이다.
  - $\sigma()$: 시그모이드 함수를 표현한 것이다.

$$\bold o=\sigma (\bold x_t\bold W^{(\bold o)}_{\bold x}+\bold h_{t-1}\bold W^{(\bold o)}_{\bold h}+\bold b^{\bold o})$$

- 결과적으로 $\bold o$와 $\tanh (c_t)$의 원소별 곱을 $\bold h_t$로 출력한다.
  - 여기서 말하는 곱은 원소별 곱으로 아다마르 곱(Hadamard product)라고 하며 $\odot$으로 표기한다.
  - 아다마르 곱으로 output 게이트 연산을 표현하면 아래와 같다.

$$\bold h_t=\bold o \odot \tanh(\bold c_t)$$

- $\tanh$의 출력은 -1.0 ~ 1.0의 실수이다. <strong>정보의 강약(정도)</strong>를 표시한다고 해석할 수 있다.
  - 시그모이드 함수의 출력은 0.0 ~ 1.0의 실수이며 데이터를 <strong>얼마만큼 통과</strong>시킬지를 정하는 비율이다.
  - 따라서 주로 게이트에는 시그모이드 함수가, 실질적인 정보에는 $\tanh$ 함수가 활성화 함수로 사용된다.

<br>

## 2-4. forget 게이트
- $\bold c_{t-1}$의 기억 중에서 불필요한 기억을 잊게 해주는 게이트를 <strong>forget 게이트(망각 게이트)</strong>라 부른다.
- fotget 게이트 전용의 가중치 매개변수가 있으며 다음의 수식으로 나타낼 수 있다. (p253)

$$\bold f = \sigma(\bold x_t \bold W^{(\bold f)}_x+\bold h_{t-1}\bold W^{(\bold f)}_{\bold h}+\bold b^{(\bold f)})$$

- $\bold f$가 구해졌다면 이전 기억 셀인 $\bold c_{t-1}$과 원소별 곱, 즉 $\bold c_t=\bold f \odot \bold c_{t-1}$을 하여 기억셀을 계산한다.

<br>

## 2-5. 새로운 기억 셀
- forget 게이트만 거치게 되면 기억 셀은 잊기만 하기 때문에 새로 기억해야할 정보를 추가한다.
- 새로운 정보를 넣는 것은 $\tanh$ 노드를 추가한다.
  - 게이트가 아닌 <strong>새로운 정보를 추가</strong>하는 것이므로 $\tanh$를 사용하는 것이다.
  - 수식은 아래와 같다.

$$\bold g =\tanh(\bold x_t \bold W^{(\bold g)}_x+\bold h_{t-1}\bold W^{(\bold g)}_\bold h + \bold b^{(\bold g)})$$

- 위의 새로운 기억 $\bold g$가 $\bold c_{t-1}$에 더해져 새로운 기억이 생긴다. (p254)

<br>

## 2-6. input 게이트
- 앞서 다룬 $\bold g$에 input 게이트를 추가한다.
- input 게이트는 $\bold g$에 각 원소가 새로 추가되는 정보로써의 가치가 얼마나 큰지를 판단한다.
- input 게이트를 $\sigma$로, 출력을 $\bold i$로 표기하면 수식은 다음과 같다.
  - 이후 $\bold i$와 $\bold g$의 원소별 곱 결과를 기억 셀에 추가한다.

$$\bold i=\sigma(\bold x_t \bold W^{(\bold i)}_x +\bold h_{t-1}\bold W^{(\bold i)}_{\bold h}+\bold b^{(\bold i)})$$

- 이번에 대루는 내용은 LSTM의 대표적인 내용이지만 게이트 연결 방법이 다른 계층도 존재한다.

<br>

## 2-7. LSTM의 기울기 흐름
- 기억 셀에 전달되는 역전파는 '$+$'노드와 '$\times$' 노드만을 지나게 된다.
  - '$+$' 노드는 상류에서 전해지는 기울기를 그대로 흘리기 때문에 문제가 없다.
  - '$\times$' 노드에서는 행렬 곱이 아닌 <strong>원소별 곱(아다마르 곱)</strong>을 계산한다.
    - 원소별 곱인 것을 포함해 다양한 이유로 기울기 소실이 일어나지 않거나 혹은 일어나기 어렵게 된다.
- '$\times$' 노드의 계산은 forget 게이트가 제어한다.
  - forget 게이트가 잊어야 한다고 판단한 기억 셀의 원소에 대해서는 기울기가 작아진다.
  - 잊어서는 안되는 원소에 대해서는 기울기가 약화되지 않은 채 과거 방향으로 전해진다.

<br><br>

# 3. LSTM 구현
- 최초 한 단계의 LSTM을 구현하기 위해 수행하는 계산들을 정리하면 아래와 같다.
  - 주목할 점은 $\bold f, \bold g, \bold i, \bold o$에 포함되어 있는 <strong>affine transformation</strong>이다.
  - affine transformation이란 행렬 변환과 평행 이동을 결합한 형태로 $\bold x\bold W_{\bold x}+\bold h\bold W_{\bold h}+\bold b$ 형태의 식을 의미한다.
  - 구현할 때에는 이 공통된 affine transformation을 하나로 정리할 수 있다.

$$\begin{align*}&\bold f = \sigma(\bold x_t \bold W^{(\bold f)}_x+\bold h_{t-1}\bold W^{(\bold f)}_{\bold h}+\bold b^{(\bold f)}) \\
&\bold g =\tanh(\bold x_t \bold W^{(\bold g)}_x+\bold h_{t-1}\bold W^{(\bold g)}_\bold h + \bold b^{(\bold g)})
\\&\bold i=\sigma(\bold x_t \bold W^{(\bold i)}_x +\bold h_{t-1}\bold W^{(\bold i)}_{\bold h}+\bold b^{(\bold i)})
\\&\bold o=\sigma (\bold x_t\bold W^{(\bold o)}_{\bold x}+\bold h_{t-1}\bold W^{(\bold o)}_{\bold h}+\bold b^{\bold o})\end{align*}$$
$$\bold c_t=\bold f \odot \bold c_{t-1}+\bold g \odot \bold i$$
$$\bold h_t=\bold o\odot \tanh(\bold c_t)$$

- affine transformation을 정리하면 다음 식과 같다.
  - 총 4번 수행하던 affine transformation을 단 1회의 계산으로 끝마칠 수 있다.

$$\begin{align*}&\bold x_t[\bold W^{(\bold f)}_{\bold x} \quad \bold W^{(\bold g)}_{\bold x} \quad \bold W^{(\bold i)}_{\bold x}\quad \bold W^{(\bold o)}_{\bold x}] \quad 
\\+ \quad &\bold h_{t-1}[\bold W^{(\bold f)}_{\bold h} \quad \bold W^{(\bold g)}_{\bold h} \quad \bold W^{(\bold i)}_{\bold h}\quad \bold W^{(\bold o)}_{\bold h}] \quad \\+ \quad &[\bold b^{(\bold f)} \quad \bold b^{(\bold g)} \quad \bold b^{(\bold i)}\quad \bold b^{(\bold o)}]\end{align*}$$

- 구현된 코드는 common/time_layer.py의 LSTM 클래스에 있다.

<br>

## 3-1. Time LSTM 구현
- Time LSTM은 $T$개분의 시계열 데이터를 한꺼번에 처리하는 계층이다.
- 마찬가지로 Truncated BPTT를 통해 순전파는 그대로 진행하고 역전파만 적당한 길이로 끊는다.
- 코드는 common/time_layers.py의 TimeLSTM 클래스에 있다.

<br><br>

# 4. LSTM을 사용한 언어 모델
- 언어 모델은 앞장의 Time RNN에서 사용한 구조와 동일하며 Time RNN의 위치에 Time LSTM을 넣은 것이다.
- 코드는 ch06/rnnlm.py이다.
- PTB 데이터셋의 훈련 데이터 전부를 학습하는 코드는 ch06/train_rnnlm.py에 있다.

<br><br>

# 5. RNNLM 추가 개선
## 5-1. LSTM 계층 다층화
- RNNLM으로 정확한 모델을 만들고자 하는 경우 LSTM 계층을 깊게 쌓아 효과를 볼 수 있다.
  - 말 그대로 복수개의 LSTM 층을 층층히 쌓는 것이다.
  - 신경망을 더 깊게 쌓을수록 모델의 표현력이 좋아진다.

<br>

## 5-2. 드롭아웃에 의한 과대적합 억제
- LSTM을 깊게 쌓는 등 표현력이 풍부한 모델을 얻을 때 문제는 <strong>과대적합(overfitting)</strong>이다. 
- 과대적합을 억제하는 전통적인 방법은 크게 다음 두 가지가 있다.
  - 훈련 데이터의 양 늘리기
  - 모델의 복잡도 줄이기
  - 모델의 복잡도에 패널티를 주는 정규화(normalization)
- 이번에 설명할 <strong>드롭아웃(dropout)</strong>은 훈련 시 계층 내의 뉴런 몇 개를 무작위로 무시하고 학습하는 방법이다.
  - 일종의 정규화라 볼 수도 있다.
- 단, RNN이나 LSTM의 경우 드롭아웃을 시계열 방향으로 배치하는 것은 좋지 못한 구조이다.
  - 그 이유는 시간이 흐름에 따라 정보가 사라질 수도 있으며 이로인해 시간에 비례해 노이즈가 쌓일 수 있다.
- 따라서 직관적으로 설명하면 드롭아웃은 input과 output의 사이에 배치하고, 각 시간과 시간 사이의 정보에는 적용하지 않는다.
  - 다만 변형 드롭아웃(Variational Dropout) 등 시간 방향으로 적용을 하는 경우도 존재하긴한다.
  - 변형 드롭아웃은 깊이 방향과 시간 방향 모두 적용이 가능하며 같은 계층에 속한 드롭아웃들은 같은 마스크(mask)를 공유한다.

<br>

## 5-3. 가중치 공유
- 언어 모델을 개선하는 간단한 트릭 중에는 가중치 공유(weight tying)가 있다.
  - 간단히 다른 계층이 가중치를 공유하는 것이다.
  - 가중치를 공유함으로써 학습하는 매개변수가 크게 줄고 정확도도 향상되게 된다.
- 정보에 같은 규칙을 적용하는 경우에는 유의미하지만 다른 규칙을 적용하는 레이어들 간에는 좋지 못하다.

<br>

## 5-4. 개선된 RNNLM 구현
- 가중치 공유를 구현한 코드는 ch06/better_rnnlm.py에 있다. 개선점은 다음 세 가지이다.
  - LSTM 계층의 다층화 (2층)
  - 드롭아웃 (깊이 밯양으로만 적용)
  - 가중치 공유(Embedding 계층과 Affine 계층에서 가중치 공유)
- 학습과 관련된 코드는 ch06/train_better_rnnlm.py에 있다.

<br>

## 5-5. 첨단 연구로
- 최첨단 모델들도 빠르게 나오고 있음을 보여준다.