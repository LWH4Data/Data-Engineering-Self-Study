# 1. 수학과 파이썬 복습
## 1-1. 벡터와 행렬
- 벡터는 **크기**와 **방향**을 가진 양이다.
  - 숫자가 **일렬로 늘어선 집합**으로 표현할 수 있으며 파이썬에서는 **1차원 배열**로 취급할 수 있다.
  - 행렬은 2차원 형태(사각형 형상)로 늘어선 것이다.
- 벡터와 행렬을 확장하여 숫자 집합을 $N$ 차원으로 표현할 수 있으며 이를 일반적으로 **텐서**라 한다.
- 벡터는 숫자를 세로로 나열하는 **열벡터**와 가로로 나열하는 **행 벡터** 두 가지 종류가 있다.
- 벡터와 행렬은 **np.array() 메서드**로 생성할 수 있다. 이 메서드는 넘파이의 다차원 배열 클래스인 **np.ndarray 클래스를 생성**한다.
  - np.ndarray 클래스에는 다양한 메서드와 인스턴스가 있다. shape은 다차원 배열의 형상을, ndim은 차원 수를 담고 있다.

<br>

## 1-2. 행렬의 원소별 연산

```python
# 1. 원소별 연산.
W = np.array([[1, 2, 3], [4, 5, 6]])
X = np.array([[0, 1, 2], [3, 4, 5]])

# 다차원 배열들에서 서로 대응하는 원소끼리 연산이 이루어진다.
W + X
W * X
```

<br>

## 1-3. 브로드캐스트

```python
# 1. 브로드캐스트 연산.
A = np.array([[1, 2], [3, 4]])

# 행렬에 곱해지는 스칼라 10을 일치하는 차원으로 변환하여 연산.
A * 10

# 다른 예.
A = np.array([[1, 2], [3, 4]])
b = np.array([10, 20])
A * b
```

<br>

## 1-4. 벡터의 내적과 행렬의 곱
- 두 개의 벡터 $\bold x = (x_1, ...,x_n)$과 $\bold y=(y_1, ..., y_n)$의 내적은 아래와 같다.
  - 벡터의 내적은 직관적으로 두 벡터가 얼마나 같은 방향을 향하고 있는가를 나타낸다. 
  - 벡터의 크기가 1인 경우 두 완전 같은 방향을 향하는 두 벡터의 내적은 1이다. 반대 방향인 경우에는 -1이 된다.
- 벡터의 내적과 행렬의 곱 모두에 np.dot()을 활용할 수 있으나 가능하면 둘을 구분하여 코드의 논리와 의도를 명확히 하는 것이 좋다.

$$ x \cdot y = x_1y_1+x_2y_2+...+x_ny_n $$

```python
# 1. 벡터의 내적.
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
np.dot(a, b)

# 2. 행렬의 곱
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
np.matmul(A, B)
```

<br>

## 1-5. 행렬 형상 확인
- 행렬이나 벡터를 사용해 계산할 때에는 각각 대응하는 <strong>차원의 원소 수(형상, shape)</strong>를 일치 시켜야 한다.

<br><br>

# 2. 신경망의 추론
## 2-1. 신경망 추론 전체 그림
- 함수를 신경망으로 구현하기 위해 <strong>입력층(input layer)</strong>에는 뉴련 2개를, <strong>출력층(output layer)</strong>에는 3개를 각각 준비하고 <strong>은닉층(hidden layer)</strong>에도 적당한 뉴런 수를 배치한다.
- 각 뉴런은 노드로 표현하고 뉴런 사이의 연결은 화살표로 나타내며 이때 화살표에는 각 <strong>가중치(weight)</strong>가 존재한다.
  - <strong>가중치</strong>와 <strong>뉴런의 값</strong>을 각각 곱한 <strong>합</strong>에 <strong>활성화 함수(activation function)</strong>를 적용하여 다음 뉴런의 입력으로 전달한다.
  - 이때에는 이전 뉴런의 값에 영향을 받지 않는 <strong>편향(bias)</strong>도 더해진다.
- 인접하는 층의 모든 뉴런과 연결된 신경망은 <strong>완전연결계층(fully connected layer)</strong>이라 한다.
- 입력층의 데이터를 $(x_1, x_2)$로, 가중치를 각각 $w_{11}$과 $w_{21}$로, 긜고 편향을 $b_1$로 하면 다음과 같이 은닉층의 첫 번째 뉴런을 계산할 수 있다.
  - 즉, 가중치 합으로 계산된다.

$$ h_1 = x_1w_{11} + x_2w_{21} + b_1 $$

- 입력값, 가중치, 편향을 행렬이 아닌 단순하게 정리하면 다음과 같이 은닉층의 계산식을 다음과 같이 표현할 수 있다.
  - 단, 각 행렬의 차원이 일치해야한다.

$$ \bold h = \bold x\bold W + \bold b $$

- 다수의 샘플 데이터(미니배치, minibatch)를 한번에 연산하는 경우에는 행렬 $\bold x$의 행에 각 샘플 데이터를 하나씩 저장한다.

```python
# 1. 두 개의 샘플 데이터(미니배치)의 연산 식
import numpy as np

W1 = np.random.randn(2, 4)  # 가중치
b1 = np.random.randn(4)     # 편향
x = np.random.randn(10, 2)  # 입력, 10개의 샘플 데이터. x[0]은 0번째, x[1]은 첫 번째 샘플 데이터이다.
h = np.matmul(x, W1) + b1
```

- 완전연결계층에 의한 변환은 선형 변환이기 때문에 비선형 효과를 부여하기 위해 <strong>활성화 함수</strong>를 적용한다.
  - 여기서는 시그모이드 함수(sigmoid function)를 사용힌디.
  - 시그모이드 함수는 0에서 1사이의 실수를 출력한다.

$$ \sigma(x)= \frac{1}{1+\exp(-x)}$$

```python
# 2. 시그모이드 함수
def sigmoid(x):
    return 1 / (1 + np.exp(-x))
```

- 활성화 함수의 출력은 또 다른 완전연결계층에 다시 통과시켜 변환한다.

```python
# 3. 전체 통합 코드
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

x = np.random.randn(10, 2)
W1 = np.random.randn(2, 4)
b1 = np.random.randn(4)
W2 = np.random.randn(4, 3)
b2 = np.random.randn(3)

h = np.matmul(x, W1) + b1
a = sigmoid(h)
s = np.matmul(1, W2) + b2
```

- 출력한 차원은 각각 클래스로 분류할 수 있다.
  - 각 차원은 해당 클래스에 대응하는 점수(score)가 된다.
  - 점수란 확률이 되기 전의 값이다. 소프트맥스 함수(softmax function)에 입력하면 확률을 얻을 수 있다.

## 2-2. 계층으로 클래스화 및 순전파 구현
- 완전연결계층에 의한 변환을 Affine 계층으로, 시그모이드 함수에 의한 변환을 Sigmoid 계층으로 구현한다.
  - Affine은 기하학에서의 affine 변환에 해당한다.
  - 각 계층은 Python 클래스로 구현한다.
  - 기본 변환을 수행하는 메서드의 이름은 forward()로 한다.
- 도서의 구현 방식은 다음과 같다.
  - 모든 계층은 forward()와 backward() 메서드를 가진다.
    - 각각 forward()는 순전파를, backward()는 역전파를 의미한다.
  - 모든 계층은 인스턴스 변수인 params와 grads를 가진다.
    - params는 가중치와 편향 같은 매개변수를 담는 리스트이다.
    - grads는 params에 저장된 각 매개변수에 대응하여 해당 매개변수의 기울기를 보관하는 리스트이다.

<br><br>

# 3. 신경망의 학습
## 3-1. 손실 함수
- 일반적으로 학습 단계의 특정 시점에서 신경망의 성능을 나타내는 척도로 <strong>손실(loss)</strong>을 사용한다.
  - 손실은 입력 데이터와 예측 결과의 차이를 나타낸다.
- 신경망의 손실은 손실 함수(loss function)을 사용해 구한다.
  - 다중 클래스 분류(multi--class classification) 신경망에서는 손실 함수로 주로 교차 엔트로피 오차(Cross Entropy Error)를 이용한다.
- Softmax 계층의 출력은 확률이 되고 이는 다시 Cross Entropy Error에 전달되어 분류가 된다. Softmax 함수의 식은 다음과 같다.
  - 출력이 총 $n$개일 때, $k$번째의 출력 $y_k$를 구하는 계산식이다.
  - 소프트맥스 함수의 출력의 각 원소는 0.0이상, 1.0이하이고 총 합은 1.0이기 때문에 확률로 활용이 가능하다.

$$ y_k = \frac{\exp(s_k)}{\sum^n_{i=1}\exp(s_i)} $$

- 교차 앤트로피의 수식은 다음과 같다. 정답 레이블은 단 하나의 원소만 1이고 나머지는 0인 원핫 벡터로 표기한다.
  - $t_k$: $k$번째 클래스에 해당하는 정답 레이블.
  - $\log$: 네이피어 상수(혹은 오일러의 수) $e$를 밑으로 하는 로그이다.

$$ L=-\sum_kt_k\log y_k $$

- 미니배치를 고려한 교차 엔트로피 오차 식은 다음과 같다. 쉽게 데이터 수 $N$으로 나눈 평균손실 함수라 보면된다. 이를 통해 미니배치 크기에 상관없이 항상 일관된 척도를 얻을 수 있다.
  - $N$: 데이터의 개수
  - $t_{nk}$: $n$번째 데이터의 $k$차원째의 값이며 정답 레이블이다.
  - $y_{nk}$: 신경망의 출력이다.

$$L=-\frac{1}{N}\sum_n \sum_kt_{nk}\log y_{nk}$$

- 구현된 코드는 common/layers.py에 있다.

<br>

## 3-2. 미분과 기울기
- 산경망 학습의 목표는 손실을 최소화하는 매개변수를 찾는 것이며 이때 중요한 것들이 <strong>미분</strong>과 <strong>기울기</strong>이다.
- 어떤 함수 $y=f(x)$가 있을 때 $x$에 관한 $y$의 미분은 $\frac{dy}{dx}$라고 쓴다.
  - 이는 분모의 $x$값을 조금 변화(극한까지)시켰을 때 $y$값이 얼마나 변하는가의 <strong>변화의 정도</strong>를 나타낸다.
- 여러 개의 변수가 있어도 미분이 가능하다. 스칼라 $L$과 $x$가 벡터인 함수 $L=f(x)$에서 $x_i$번째 원소에 대한 미분은 $\frac{\partial L}{\partial x_i}$로 쓸 수 있다. 벡터 $x$에 대한 미분을 식으로 나타내는 다음과 같다.

$$\frac{\partial L}{\partial x}=\left(\frac{\partial L}{\partial x_1}, \frac{\partial L}{\partial x_2},...,\frac{\partial L}{\partial x_n} \right)$$

- 위와 같이 벡터의 각 원소에 대한 미분을 정리한 것을 기울기(gradient)라고 한다.
- $m \times n$인 행렬 $\bold W$로 된 함수 $L=g(\bold W)$의 기울기는 다음과 같이 나타낼 수 있다.
  - 이때 $\bold W$와 $\frac{\partial L}{\partial \bold W}$의 형상은 동일하다.
  - 형상이 같다는 특징은 매개변수 갱신과 연쇄 법칙을 쉽게 구현할 수 있게 해준다.
- 수학에서의 기울기는 벡터에 대한 미분으로 한정되지만, 딥러닝에서는 행렬과 텐서에 대해서도 미분을 정의하고 기울기라고 부른다.

$$\frac{\partial L}{\partial \bold W}=\begin{pmatrix}
\frac{\partial L}{\partial W_{11}} & \dots & \frac{\partial L}{\partial W_{1n}} \\
 \vdots & \ddots & \\
 \frac{\partial L}{\partial W_{m1}} & & \frac{\partial L}{\partial W_{mn}}
\end{pmatrix} $$

<br>

## 3-3. 연쇄 법칙
- 신경망의 각 매개변수에 대한 손실의 기울기는 <strong>오차역전파법(back-propagation)</strong>을 통해 구할 수 있다.
- 오차역전파법을 이해하는 것의 핵심은 연쇄 법칙(chain rule)에 있다.
  - 예를 들어 함수 $y=f(x)$와 $z=g(y)$가 있다면 $z=g(f(x))$가 된다.
  - 따라서 최종 출력 $z$는 두 함수룰 조합해 계산이 가능하다.
- 함성함수의 미분($x$에 대한 $z$의 미분)은 다음 식과 같다.

$$\frac{\partial z}{\partial x}=\frac{\partial z}{\partial y}\frac{\partial y}{\partial x}$$

- 결론은 아무리 많은 함수를 연결하더라도 연쇄 법칙을 통해 <strong>국소적인 미분</strong>을 계산할 수 있다.
- 신경망은 <strong>여러 함수가 연결</strong>된 것이라 생각할 수 있으며 오차역전파법은 이 여러 함수에 대해 <strong>연쇄 법칙을 통해 기울기</strong>를 구하는 법이다.

<br>

## 3-4. 계산 그래프
- <strong>계산 그래프</strong>는 노드와 화살표로 계산 과정을 시각적으로 보여준다.
- 마찬가지로 역전파는 연쇄 법칙을 활용하여 계산 그래프를 역으로 따라가며 수행된다.
- 값이 여러 개인 경우의 텐서나 행렬은 <strong>원소별로 독립적으로 연산을 수행</strong>한다.
- <strong>덧셈 노드</strong>는 상류로부터 받은 값에 <strong>1을 곱하여 하류</strong>로 기울기를 전파한다.

### 3-4-1. 곱셈 노드
- 곱셈 노드는 상류로부터 받은 기울기에 순전파 시의 <strong>입력을 서로 바꾼 값</strong>을 곱한다.
  - 입력이 세 개 이상이면 자기 자신을 제외한 나머지 입력을 모두 곱한다.

### 3-4-2. 분기 노드
- 분기 노드는 분기가 될 때 값이 복제가 되기 때문에 <strong>복제 노드</strong>라고도 할 수 있다.
- 역전파는 상류에서 온 <strong>기울기들의 합</strong>이 된다.

### 3-4-3. Repeat 노드
- 세 개 이상으로 분기하는 노드를 일반화하면 $N$개로 분기가 되며 이를 <strong>Repeat 노드</strong>라 한다.

```python
# 1. 길이가 D인 배열을 N개로 복제하는 Repeat node
import numpy as np
D, N = 8, 7
x = np.random.randn(1, D)    # 입력 (np.repeat 메서드로 복제 수행)
y = np.repeat(x, Nm axis=0)  # 순전파
dy = np.random.randn(N, D)   # 무작위 기울기
dx = np.sum(dy, axis=0, keepdims = True)  # 역전파 연산을 위해 모두 더함.
```

### 3-4-4. Sum 노드
- Sum 노드의 역전파는 상류로부터의 기울기를 모든 노드에 분배가 된다.
- Sum 노드의 순선파가 Repeat 노드의 역전파, Sum 노드의 역전파가 Repeat 노드의 순전파이다.

```python
# 1. 덧셈 노드.
import numpy as np
D, N = 8, 7
x = np.random.randn(N, N)   # 입력
y = np.sum(x, axis=0, keepdims=True)   # 순전파

dy = np.random.randn(1, D)   # 무작위 기울기
dx = np.repeat(dy, N, axis=0)   # 역전파
```

### 3-4-5. MatMul 노드
- MatMul 노드는 행렬의 곱셈 노드를 의미한다.
- $\bold y=\bold x \bold W$를 통해 행렬의 미분을 설명한다.
  - $\bold x$: $1 \times D$ 형상
  - $\bold W$: $D \times H$ 형상
  - $\bold y$: $1 \times H$ 형상
- $\bold x$의 $i$번째 우너소에 대한 미분은 다음 식이 된다.

$$\frac{\partial L}{\partial x_i}=\sum_j\frac{\partial L}{\partial y_i}\frac{\partial y_i}{\partial x_i}$$

- $\frac{\partial y_j}{\partial x_i}=W_{ij}$가 성립하기 때문에 다음과 같이 정리할 수 있다.

$$\frac{\partial L}{\partial x_i}=\sum_j\frac{\partial L}{\partial y_i}\frac{\partial y_i}{\partial x_i}=\sum\frac{\partial L}{\partial y_j}W_{ij}$$

- 결국 $\sum_j$를 정리하면 다음과 같이 내적으로 표현할 수 있다.

$$\frac{\partial L}{\partial x}=\frac{\partial L}{\partial y}W^T$$

- 결과적으로 곱셈의 역전파가 순전파 시의 입력을 서로 바꾼 값을 활용하는 것과 같이 행렬도 <strong>순전파 시의 입력을 서로 배꾼 행렬</strong>을 이용한다.
  - 관련 구현은 common/layers.py에 구현되어 있다.
- <strong>'[...]'</strong> 방식은 메모리의 위치가 변하지 않기 때문에 <strong>깊은 복사 방식</strong>이다. 반면 <strong>'='</strong>을 사용하는 방식은 메모리의 위치를 변화하기 때문에 <strong>얕은 복사</strong>이다.

<br>

## 3-5. 기울기 도출과 역전파 구현
### 3-5-1. Sigmoid 계층
- 시그모이드 함수를 수식으로 쓰면 $y=\frac{1}{1+\exp(-x)}$이고 미분은 $\frac{\partial y}{\partial x}=y(1-y)$가 된다.
  - 역전파에서도 미분결과인 $y(1-y)$를 곱한다.
  - 구현 코드는 common/layers.py에 있다.

### 3-5-2. Affine 게층
- Affine 계층의 순전파는 $\text {y=np.matmul(x, W) + b}$로 구현할 수 있다.
  - 편향을 더할 때에는 넘파이 브로드캐스트를 사용한다.
  - MatMul 노드로 행렬을 곱하고, Repeat 노드로 복제 후 더한다.
  - 구현은 common/layers.py에 있다.

### 3-5-3. Softmax with Loss 계층
- 소프트맥스 함수와 교차 엔트로피 오차는 Softmax with Loss라는 하나의 계층으로 구현한다.
- 소프트맥스 계층은 Softmax로, 교차 엔트로피 오차는 Cross Entropy Error 계층으로 표기한다.
  - Softmax 계층은 입력 $(a_1, a_2, a_3)$를 정규화하여 $(y_1,y_2,y_3)$를 출력한다.
- 소프트맥스 계층의 역전파는 $(y_1-t_1,y_2-t_2,y_3-t_3)$을 받고 이 데이터로부터 손실 $L$을 구해 출력한다.
  - 소프트맥스 계층의 출력은 $(y_1,y_2,y_3)$이고 $(t_1,t_2,t_3)$은 정답 레이블로 이 둘의 차이가 된다.
  - 즉 결과적으로 <strong>정답과 출력의 차이</strong>가 역전파의 시작이 되는 것이다.
  - 구현 코드는 common/layers.py에 있다.

<br>

## 3-6. 가중치 갱신
- 오차역전파법으로 기울기를 구한 뒤에는 기울기를 사용해 <strong>신경망의 매개변수를 갱신</strong>한다.
- 신경망 
  1. 미니 배치
     - 훈련 데이터 중에서 무작위로 다수의 데이터를 추출한다.
  2. 기울기 계산
     - 오차역전파법으로 각 가중치 매개변수에 대한 손실 함수의 기울기를 구한다.
  3. 매개변수 갱신
     - 기울기를 사용하여 가중치 매개변수를 갱신한다.
  4. 반복
     - 1 ~ 3 단계를 필요한 만큼 반복한다.
- 기울기는 현재의 가중치 매개변수에서 <strong>손실을 가장 크게 하는 방향</strong>을 가리킨다.
  - 따라서 갱신을 하면 해당 기울기와 <strong>반대 방향</strong>으로 갱신하여 손실을 줄인다.
  - 이와 같은 방법을 <strong>경사하강법(Gradient Descent)</strong>이라 한다.
- 가중치 갱신 기법의 종류는 다양하다.
  - 도서에서는 가장 단순한 방법인 확률적경사하강법(Stochastic Gradient Desscent, SGD)를 사용한다.
    - 확률적이라는 의미는 무작위로 선택된 데이터에 대한 기울이를 이용함을 의미한다.
  - 확률적경사하강법은 기울기 방향으로 일정한 거리만큼 갱신을 하는 것으로 식은 다음과 같다.
    - $\bold W$: 가중치 매개변수
    - $\frac{\partial L}{\partial \bold W}$: $\bold W$에 대한 손실 함수의 기울기.
    - $\eta$: 학습률(learning rate)을 나타내며 실제로 0.01 혹은 0.001과 같은 값을 미리 정해 사용한다.
- 코드는 common/optimizer.py에 있다.

$$\bold W \leftarrow W-\eta \frac{\partial L}{\partial \bold W}$$

<br><br>

# 4. 신경망으로 문제를 풀다
## 4-1. 스파이럴 데이터셋
- ch01/show_spiral_dataset.py의 실습코드 확인.

<br>

## 4-2. 신경망 구현
- 신경망의 구현은 ch01/two_layer_net.py의 실습코드.

<br>

## 4-3. 학습용 코드
- ch01/train_custom_loop.py

<br>

## 4-4. Trainer 클래스 
- ch01/train.py

<br><br>

# 5. 계산 고속화
## 5-1. 비트 정밀도
- 넘파이의 부동소수점 수는 기본적으로 64비트 데이터 타입을 사용한다.
  - 이때 신경망의 추론과 학습은 32 비트 부동소수점 수로도 문제가 없다면 메모리 관점에서 항상 32비트가 더 좋다고 할 수 있다.
  - 데이터를 전송하는 버스 대역폭(bus bandwidth)이 병목이 되는 경우도 동일하게 데이터 타입이 작은 것이 유리하다.
    - 정확히는 CPU나 GPU의 아키텍처에 따라 다르다.
- 도서는 일반적으로 32비트 연산을 사용한다.
  - 일반적으로 CPU와 GPU는 32비트 연산을하기 때문에 16비트로 줄여도 혜자가 없을 수 있다.
  - 최근에는 16비트, 8비트 등 다양한 연산장치가 나오고 있다.
  - 저장 자체에서는 16비트로 가중치를 저장하는 것에 이점이 있다.

<br>

## 5-2. GPU(쿠파이)
- 딥러닝의 계산은 대량의 <strong>곱하이 연산</strong>으로 구성되며 대부분 <strong>병렬</strong>로 계산할 수 있다. 따라서 CPU보다 일반적으로 <strong>GPU</strong>가 유리하다.
- 도서에서는 쿠파이를 사용함.
  - 간단하게 엔디비아 GPU를 사용한 병렬 계산을 수행할 수 있다.
  - 넘파이와의 호환을 지원한다.
  - 기본적으로 CPU사용하되 config를 통해 GPU를 사용할 수 있다.