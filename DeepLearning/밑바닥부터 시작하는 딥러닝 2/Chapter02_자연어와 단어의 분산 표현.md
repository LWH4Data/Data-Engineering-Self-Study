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
- 