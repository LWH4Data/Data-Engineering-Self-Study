import sys
sys.parh.append('..')
import numpy as np
from common.functions import softmax
from ch06.rnnlm import Rnnlm
from ch06.better_rnnlm import BetterRnnlm

class RnnlmGen(Rnnlm):
    '''
    start_id: 최초로 주는 단어의 ID
    skip_ids: 샘플링에 포함하지 않을 단어 ID (주로 전처리된 단어들 e.g. <unk>, <eos>).
    sample_size: 샘플링하는 단어의 수
    '''
    def generate(self, start_id, skip_ids=None, sample_size=100):
        word_ids = [start_id]

        x = start_id
        while len(word_ids) < sample_size:
            x = np.array(x).reshape(1, 1)

            # 각 단어의 점수를 출력
            score = self.predict(x)

            # 소프트맥스 함수를 이용해 정규화하여 확률분포 p를 얻음.
            p = softmax(score.flatten())

            # 위에서 얻은 p를 통해 다음 단어를 샘플링.
            sampled = np.random.choice(len(p), size=1, p=p)

            # skip_ids가 아닌 경우 (혹은 없는 경우) 그대로 진행.
            if (skip_ids is None) or (sampled not in skip_ids):
                x = sampled
                word_ids.append(int(x))

        return word_ids

    def get_state(self):
        return self.lstm_layer.h, self.lstm_layer.c

    def set_state(self, state):
        self.lstm_layer.set_state(*state)

class BetterRnnlmGen(BetterRnnlm):
    def generate(self, start_id, skip_ids=None, sample_size=100):
        word_ids = [start_id]

        x = start_id
        while len(word_ids) < sample_size:
            x = np.array(x).reshape(1, 1)
            score = self.predict(x).flatten()
            p = softmax(score).flatten()

            sampled = np.random.choice(len(p), size=1, p=p)
            if (skip_ids is None) or (sampled not in skip_ids):
                x = sampled
                word_ids.append(int(x))

            return word_ids

    def get_state(self):
        states = []
        for layer in self.lstm_layers:
            states.append((layer.h, layer.c))
        return states

    def set_state(self, states):
        for layer, state in zip(self.lstm_layers, states):
            layer.set_state(*state)