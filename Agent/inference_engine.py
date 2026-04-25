import numpy as np
from collections import deque
from sklearn.metrics import f1_score


class InferenceEngine:
    """
    Maintains online adaptive defender statistics
    """

    def __init__(self, window_size=500, num_classes=5):
        self.window_size = window_size
        self.num_classes = num_classes

        self.y_true = deque(maxlen=window_size)
        self.y_pred = deque(maxlen=window_size)

        self.p_def = np.ones(3) / 3
        self.p_att = np.ones(2) / 2

    # -----------------------------------------------------
    # update rolling metrics
    # -----------------------------------------------------
    def update(self, pred_class, true_class=0):
        self.y_pred.append(pred_class)
        self.y_true.append(true_class)

        if len(self.y_true) < 20:
            return 0.0, self.p_def, self.p_att

        macro_f1 = f1_score(
            list(self.y_true),
            list(self.y_pred),
            average="macro",
            zero_division=0
        )

        self._update_strategies(macro_f1)

        return float(macro_f1), self.p_def.tolist(), self.p_att.tolist()

    # -----------------------------------------------------
    # simple adaptive strategy update
    # -----------------------------------------------------
    def _update_strategies(self, f1):
        self.p_def = self.p_def * (1 + f1)
        self.p_def /= self.p_def.sum()

        self.p_att = self.p_att * (1 + (1 - f1))
        self.p_att /= self.p_att.sum()
