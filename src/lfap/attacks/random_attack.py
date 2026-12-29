import numpy as np 
from ._base import _Attack

class RandomAttack(_Attack):
  """
    Random attack. Only using for binary datasets.

    Args:
      - X_train: numpy array of shape (num_samples, num_features)
      - y_train: numpy array of shape (num_samples,)
      - flip_ratio: float in [0, 1]
      - mode: string in ["symmetric", "asymmetric"]
      - src_class: any, only used in asymmetric mode
      - target_class: any, only used in asymmetric mode
      - seed: int
    
    Methods:
      - num_of_samples: int
      - num_of_flips: int
      - attack: tuple of numpy arrays (y_train_flipped, flip_indices)

    Returns:
      - y_train_flipped: numpy array of shape (num_samples,)
      - flip_indices: numpy array of shape (num_flips,)
  """

  def __init__(self, X_train, y_train, flip_ratio, mode, src_class, target_class, seed):
    super().__init__(X_train, y_train, flip_ratio, mode, src_class, target_class)
    self.seed = seed 
  
  def _get_candidates(self):
    return np.where(self.y_train == self.src_class)[0]
  
  def _symmetric_attack(self):
    rng = np.random.default_rng(self.seed)

    flip_indices = rng.choice(self.num_of_samples(), self.num_of_flips(), replace=False)

    y_train_copy = np.copy(self.y_train)
    y_train_copy[flip_indices] = 1 - y_train_copy[flip_indices]

    return y_train_copy, flip_indices
  
  def _asymmetric_attack(self):
    rng = np.random.default_rng(self.seed)

    candidates = self._get_candidates()

    if len(candidates) == 0:
      raise ValueError('No samples in src_class.')
      
    num_flips = self.num_of_flips()

    if num_flips > len(candidates):
      raise ValueError('Number of flips is greater than number of candidates.')
    
    flip_indices = rng.choice(candidates, num_flips, replace=False)

    y_train_copy = np.copy(self.y_train)
    y_train_copy[flip_indices] = self.target_class

    return y_train_copy, flip_indices
