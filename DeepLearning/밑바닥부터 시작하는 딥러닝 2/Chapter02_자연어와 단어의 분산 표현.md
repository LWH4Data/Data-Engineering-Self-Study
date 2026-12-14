# 1. 자연어 처리란
- 한국어와 영어 등 우리가 평소에 쓰는 말을 <strong>자연어(natural language)</strong>라 하며 <strong>자연어 처리(Natural Language Processing, NLP)</strong>는 자연어를 처리하는 분야이다.
  - 이런 자연어는 기계어와 달리 똑같은 의미의 문장도 여러 형태로 표현할 수 있거나 문장의 뜻이 애매할 수 있다.

<br>

## 1-1. 단어의 의미
- 단어는 의미의 최소 단위로 컴퓨터에게 전달하는데 있어 중요하다.
- 이번 장에서는 시소러스를 활용한 기법, 통계 기반 기법, 추론 기반 기법(word2vec)을 차례로 배운다.

<br><br>

# 2. 시소러스
- 시소러스란 (기본적으로는) 유의어 사전으로 <strong>뜻이 같은 단어(동의어)</strong>나 <strong>뜻이 비슷한 단어(유의어)</strong>가 한 그룹으로 분류되어 있다.
- 시소러스를 구성할 때 각 단어의 관계를 그래프로 정의하는 등 모든 단어에 대한 유의어 집합을 네트워크로 만들어 컴퓨터가 활용하도록 할 수도 있다.

<br>

## 2-1. WordNet
- 자연어 처리 분야에서 가장 유명한 시소러스는 <strong>WordNet</strong>이다. 프린스턴 대학교에서 1985년부터 구축하기 시작한 시소러스이다.

<br>

## 2-2. 시소러스의 문제점
- 시대 변화에 대응하기 어렵다.
- 사람을 쓰는 비용이 크다.
- 단어의 미묘한 차이를 표현할 수 없다.

<br><br>

# 3. 통계 기반 기법
- 통계 기반 기법을 살펴 보는데에는 말뭉치(corpus)를 사용한다.
  - 말뭉치란 자연어 처리 연구나 애플리케이션을 염두하고 수집된 대규모 텍스트 데이터이다.
  - 말뭉치는 결국 사람이 쓴 글들로 자연어에 대한 사람의 지식이 충분히 담겨있다다고 볼 수 있다.
- 말뭉치는 텍스트 데이터에 대한 추가 정보가 포함되는 경우가 있으며 이런 추가 정보는 새로운 레이블을 트리 구조 등으로 가공하여 주어지는 것이 일반적이다.

<br>

## 3-1. 파이썬으로 말뭉치 전처리하기
- 전체 코드는 common/util.py 참고.

```python
# 1. 파이썬을 통한 말뭉치처리.
text = 'You say goodbye and I say hello.'
text = text.lower()
text = text.replace('.', ' .')
text

# 공백 대신 일반적으로 정규표현식(regular expression)을 통해 단어를
# 분할 할 수 있다.
words = text.split(' ')
words

word_to_id = {}
id_to_word = {}

for word in words:\
    if word not in word_to_id:
        new_id = len(word_to_id)
        word_to_id[word] = new_id
        id_to_word[new_id] = word
id_to_word
word_to_id
id_to_word[1]
word_to_id['hello']

# 단어 목록을 ID 목록으로 변경.
import numpy as np
corpus = [word_to_id[w] for w in words]
corpus = np.array(corpus)
corpus
```

<br>

## 3-2. 단어의 분산 표현
- 단어의 의미를 정확하게 파악할 수 있는 <strong>벡터 표현</strong>을 활용하며 이를 자연어 처리 분야에서는 <strong>분산 표현(distributional representation)</strong>이라고 한다.

<br>

## 3-3. 분포 가설
- 자연어 처리 역사에서 단어를 벡터로 표현하는 연구는 많았다. 거의 모든 기법은 <strong>단어의 의미는 주변 단어에 의해 형성</strong>된다는 것을 기반으로 한다.
  - 이는 <strong>분포 가설(distributional hypothesis)</strong>이라고도 한다.
- 분포 가설이 말하고자하는 바는 단어 자체에는 의미가 없고, 해당 단어가 사용된 <strong>맥락(context)</strong>이 의미를 형성한다는 것이다.
- 맥락이란 특정 단어를 중심에 둔 주변 단어를 의미하며 맥락의 크기(<strong>주변 단어를 몇 개나 포함</strong>할 것인지)를 <strong>윈도우 크기(window size)</strong>라고 한다.
  - 윈도우 크기가 1이면 좌우 한 단어씩, 2이면 좌우 두 단어씩을 의미한다.
  - 항상 좌우 대칭인 것은 아니며 왼쪽 혹은 오른쪽 만을 고려하거나 문장의 시작과 끝을 고려하는 등 다양한 방법이 존재한다.

<br>

## 3-4. 동시발생 행렬
- 분포 가설 중 주변 단어를 <strong>세어보는 방법</strong>을 <strong>통계 기반(statistical based) 기법</strong>이라고 도서에서는 칭한다.
- 각 단어를 컬럼으로하여 윈도우를 기준으로 출력된 <strong>벡터를 행렬</strong>로 나타낼 수 있다. (p91).
  - 모든 단어에 대해서 <strong>동시 발생하는 단어를 표</strong>로 정리할 수 있으며 이를 <strong>동시발생 행렬(co-occurrence matrix)</strong>이라고 한다.
- 구현된 함수는 common/util.py에 있다.

```python
# 1. 문장 전처리
import sys
sys.path.append('..')
import numpy as np
from common.util import preprocess

text = 'You say goodbye and I say hello.'
corpus, word_to_id, id_to_word = preprocess(text)

print(corpus)
# [0 1 2 3 4 1 5 6]

print(id_to_word)
# {0: 'you', 1: 'say', 2: 'goodbye', 3: 'and', 4: 'i', 5: 'hello', 6: '.'}
```

```python
# 2. 동시발생 행렬 입력.
C = np.array([
    [0, 1, 0, 0, 0, 0, 0],
    [1, 0, 1, 0, 1, 1, 0],
    [0, 1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 1, 0, 0],
    [0, 1, 0, 1, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 1, 0]
], dtype=np.int32)

# ID가 0인 단어의 벡터 표현
print(C[0])

# ID가 4인 단어의 벡터 표현
print(C[4])

# "goodbye"의 벡터 표현
print(C[word_to_id['gppdbye']])
```

<br>

## 3-5. 벡터 유사도
- 벡터 사이의 유사도를 측정할 때에는 <strong>코사인 유사도(cosine similarity)</strong>를 자주 이용한다.
  - 두 벡터 $\bold x=(x_1, x_2, x_3, \dots,x_n)$과 $\bold y=(y_1,y_2,y_3,\dots,y_n)$이 있다면 코사인 유사도는 다음과 같이 나타낼 수 있다.
  - <strong>벡터의 크기</strong>인 <strong>norm</strong>을 통해 계산하며 여기서는 <strong>L2 노름</strong>을 계산한다.
- 코사인 유사도를 직관으적으로 설명하면 <strong>두 벡터가 가리키는 방향</strong>이 얼마나 비슷한가 이다.
- 코드는 common/util.py의 cos_similarity() 함수에 있다.

  $$\text{similarity(x, y)}=\frac{\bold x \cdot \bold y}{\lVert \bold x \rVert \lVert \bold y \rVert}=\frac{x_1y_1+\dots+x_ny_n}{\sqrt {x^2_1+\dots+x^2_n}\sqrt {y^2_1+\dots+y^2_n}}$$

<br>

## 3-6. 유사 단어의 랭킹 표시
- 코사인 유사도 검색 결과를 유사도 순으로 출력하는 함수 most_similar()는 common/util.py에 있다.
- argsort() 메서드를 활용한 코드는 ch02/most_similar.py에 있다.

<br><br>

# 4. 통계 기반 기법 개선하기
## 4-1. 상호정보량
- 동시발생하는 단어를 기준으로 하는 것은 그리 좋은 특징은 아니다.
  - 예를 들어 'the'와 관은 관사의 경우 동시발생하는 빈도가 크기 때문이다.
- 위와 같은 문제를 해결하기 위해 <strong>점별 상호정보량(Pointwise Mutual Information, PMI)</strong>을 사용한다.
  - PMI가 높을수록 관련성이 높음을 의미한다.
  - PMI은 확률 변수 $x$와 $y$에 대해 다음 식으로 정의된다.
    - $P(x)$: $x$가 일어날 확률
    - $P(y)$: $y$가 일어날 확률
    - $P(x, y)$: $x$와 $y$가 동시에 일어날 확률

$$\text {PMI}(x, y)=\log_2\frac{P(x,y)}{P(x)P(y)}$$

- 동시발생 행렬 $C$가 있고 말뭉치에 포함된 단어 수를 $N$이라 한다면 동시발생 행렬의 PMI는 다음과 같다.

$$\text{PMI}(x,y)=\log_2\frac{P(x,y)}{P(x)P(y)}=\log_2\frac{\frac{C(x, y)}{N}}{\frac{C(x)}{N}\frac{C(y)}{N}}=\log_2\frac{C(x,y)\cdot N}{C(x)C(y)}$$

- 단, PMI는 두 단어의 동시발생 횟수가 0이면 $\log_20=-\infty$가 된다는 문제가 있다.
  - 위의 문제를 피하기 위해 실제로 구현을 할 때에는 양의 상호정보량(Positive PMI, PPMI)을 사용한다.
  - PPMI는 PMI가 음수일 때 0으로 표현한다.
  - 식은 다음과 같다.

$$\text{PPMI}(x,y)=\max(0, PMI(x,y))$$

- 구현된 코드는 common/util.py에 있다.
- 동시발생 행렬을 PPMI 행렬로 변환하는 코드는 ch02/ppmi.py에 있다.
- 단, PPMI 또한 몇 가지 문제가 존재한다.
  - 말뭉치의 어휘 수가 증가함에 따라 각 단어의 벡터의 <strong>차원 수</strong>도 증가한다.
  - 행렬의 대부분의 원소들이 <strong>0</strong>이다. 이는 각 원소의 <strong>중요도가 낮음</strong>을 의미한다.
- PPMI의 위와 같은 문제를 완화한 방법이 벡터의 차원 감소이다.

<br>

## 4-2. 차원 감소
- <strong>차원 감소(dimensionality reduction)</strong>란 문자 그대로 벡터의 차원을 줄이는 방법을 의미한다.
  - 중요한 정보는 최대한 유지하는 것이 핵심이다.
- 원소 대부분이 0인 행렬 또는 벡터를 <strong>희소행렬(sparse matrix)</strong> 혹은 <strong>희소 벡터(sparse vector)</strong>라 한다.
  - 차원 감소를 통해 희소벡터는 원소 대부분이 0이 아닌 <strong>밀집벡터</strong>로 변환된다.
  - 변환된 밀집벡터는 <strong>단어의 분산 표현</strong>이 된다.
- 차원을 감소시키는 방법에는 여러가지가 있지만 도서에서는 <strong>SVD(특잇값 분해, Singular Value Decomposition)</strong>를 활용한다.
  - 특잇값 분해는 임의의 행렬을 세 행렬의 곱으로 분해하며 수식으로는 다음과 같이 나타낼 수 있다.
    - $\bold U$와 $\bold V$는 직교행렬(orthogonal)이고, 열벡터는 서로 직교한다.
    - $\bold S$는 대각행렬(diagonal matrix)로 대각성분 외에는 모두 0인 행렬이다.

$$\bold X=\bold{USV^T}$$

<br>

## 4-3. SVD에 의한 차원 감소
- SVD에 대한 코드는 ch02/count_method_small.py에 있다.

<br>

## 4-4. PTB 데이터셋
- 이번에는 더 큰 데이터 셋인 펜 트리뱅크(Penn Treebank, PTB)를 사용한다.
  - 주로 주어진 기법의 품질을 측정하는 벤치마크로 자주 이용된다.
- PTB를 전처리하는 코드는 dataset/ptb.py에 있다.
- PTB를 사용하는 예는 ch02/show_ptb.py에 있다.

<br>

## 4-5. PTB 데이터셋 평가
- PTB 데이터셋에 SVD를 적용하는 것은 큰 행렬에 적용을하는 것이므로 고속 SVD를 활용한다.
- 코드는 ch02/count_method_big.py에 있다.