from common.np import *
from common.layers import *
from common.functions import sigmoid

class RNN:

    # 가중치 두 개와 편향 하나를 입력으로 받는다.
    def __init__(self, Wx, Wh, b):
        self.params = [Wx, Wh, b]
        # 각 매개변수에 대응하는 형태로 기울기를 초기화하여 grads에 담는다.
        self.grads = [np.zeros_like(Wx), np.zeros_like(Wh), np.zeros_like(b)]
        # 역전파 계산 시 사용하는 중간 데이터를 담을 cache를 None으로 초기화 한다.
        self.cache = None

        def forward(self, x, h_prev):
            Wx, Wh, b = self.params
            t = np.dot(h_prev, Wh) + np.dot(x, Wx) + b
            h_next = np.tanh(t)

            self.cache = (x, h_prev, h_next)
            return h_next

        def backward(self, dh_next):
            Wx, Wh, b = self.params
            x, h_prev, h_next = self.cache

            dt = dh_next * (1 - h_next ** 2)
            db = np.sum(dt, axis=0)
            dWh = np.dot(h_prev.T, dt)
            dh_prev = np.dot(dt, Wh.T)
            dWx = np.dot(x.T, dt)
            dx = np.dot(dt, Wx.T)

            self.grads[0][...] = dWx
            self.grads[1][...] = dWh
            self.grads[2][...] = db

            return dx, dh_prev

class TimeRNN:
    def __init__(self, Wx, Wh, b, stateful=False):
        self.parms = [Wx, Wh, b]
        self.grads = [np.zeros_like(Wx), np.zeros_like(Wh), np.zeros_like(b)]
        self.layers = None

        self.h, self.dh = None, None
        self.statefule = stateful

        '''
        - xs: T개 분량의 시계열 데이터를 하나로 모은 것이다.
          - 미지배치 크기를 N, 입력 벡터의 차원 수를 D라하면 (N, T, D)가 된다.
        '''
        def forward(self, xs):
            Wx, Wh, b = self.params
            N, T, D = xs.shape
            D, H = Wx.shape

            self.layers = []
            # hs는 처음 문장 출력값을 담을 그릇이다.
            hs = np.empty((N, T, H), dtype='f')

            if not self.stateful or self.h is None:
                self.h = np.zeros((N, H), dtype='f')

                # T회 반복하며 RNN 계층을 layers에 축적한다.
                for t in range(T):
                    layer = RNN(*self.params)
                    self.h = layer.forward(xs[:, t, :], self.h)
                    hs[:, t, :] = self.h
                    self.layers.append(layer)

                # 다음으로 넘길 문장의 출력값을 반환한다.
                return hs

            def backward(self, dhs):
                Wx, Wh, b = self.params
                N, T, H = dhs.shape
                D, H = Wx.shape

                dxs = np.empty((N, T, D), dtype='f')
                dh = 0
                grads = [0, 0, 0]
                for t in reversed(range(T)):
                    layer = self.layers[t]
                    # RNN은 결과가 두 개로 분기되기 때문에 역전파 때에는 둘을 더해서 받는다.
                    dx, dh = layer.backward(dhs[:, t, :] + dh)
                    dxs[:, t, :] = dx

                    for i, grad in enumerate(layer.grads):
                        grads[i] += grad

                    for i, grad in enumerate(grads):
                        self.grads[i][...] = grad
                    self.dh = dh

                    return dxs

            # Time RNN 계층의 은닉 상태를 설정하는 메서드
            def set_state(self, h):
                self.h = h

            # Time RNN 은닉 상태를 초기화하는 메서드
            def reset_state(self):
                self.h = None

class TimeEmbedding:
    def __init__(self, W):
        self.params = [W]
        self.grads = [np.zeros_like(W)]
        self.layers = None
        self.W = W

    def forward(self, xs):
        N, T = xs.shape
        V, D = self.W.shape

        out = np.empty((N, T, D), dtype='f')
        self.layers = []

        for t in range(T):
            layer = Embedding(self.W)
            out[:, t, :] = layer.forward(xs[:, t])
            self.layers.append(layer)

        return out

    def backward(self, dout):
        N, T, D = dout.shape

        grad = 0
        for t in range(T):
            layer = self.layers[t]
            layer.backward(dout[:, t, :])
            grad += layer.grads[0]

        self.grads[0][...] = grad
        return None

class TimeAffine:
    def __init__(self, W, b):
        self.params = [W, b]
        self.grads = [np.zeros_like(W), np.zeros_like(b)]
        self.x = None

    def forward(self, x):
        N, T, D = x.shape
        W, b = self.params

        rx = x.reshape(N*T, -1)
        out = np.dot(rx, W) + b
        self.x = x
        return out.reshape(N, T, -1)

    def backward(self, dout):
        x = self.x
        N, T, D = x.shape
        W, b = self.params

        dout = dout.reshape(N*T, -1)
        rx = x.reshape(N*T, -1)

        db = np.sum(dout, axis=0)
        dW = np.dot(rx.T, dout)
        dx = np.dot(dout, W.T)
        dx = dx.reshape(*x.shape)

        self.grads[0][...] = dW
        self.grads[1][...] = db

        return dx

class TimeSoftmaxWithLoss:
    def __init__(self):
        self.params, self.grads = [], []
        self.cache = None
        self.ignore_label = -1

    def forward(self, xs, ts):
        N, T, V = xs.shape

        if ts.ndim == 3:  # 정답 레이블이 원핫 벡터인 경우
            ts = ts.argmax(axis=2)

        mask = (ts != self.ignore_label)

        # 배치용과 시계열용을 정리(reshape)
        xs = xs.reshape(N * T, V)
        ts = ts.reshape(N * T)
        mask = mask.reshape(N * T)

        ys = softmax(xs)
        ls = np.log(ys[np.arange(N * T), ts])
        ls *= mask  # ignore_label에 해당하는 데이터는 손실을 0으로 설정
        loss = -np.sum(ls)
        loss /= mask.sum()

        self.cache = (ts, ys, mask, (N, T, V))
        return loss

    def backward(self, dout=1):
        ts, ys, mask, (N, T, V) = self.cache

        dx = ys
        dx[np.arange(N * T), ts] -= 1
        dx *= dout
        dx /= mask.sum()
        dx *= mask[:, np.newaxis]  # ignore_label에 해당하는 데이터는 기울기를 0으로 설정

        dx = dx.reshape((N, T, V))

        return dx