import abc
import math
import numpy as np

SYMMETRIC_MODE = "symmetric"
ASYMMETRIC_MODE = "asymmetric"

class _Attack(abc.ABC):
  """
    Base class for all attacks.

    Args:
      - X_train: numpy array of shape (num_samples, num_features)
      - y_train: numpy array of shape (num_samples,)
      - flip_ratio: float in [0, 1]
      - mode: string in ["symmetric", "asymmetric"]
      - src_class: any, only used in asymmetric mode
      - target_class: any, only used in asymmetric mode
    
    Methods:
      - num_of_samples: int
      - num_of_flips: int
      - attack: tuple of numpy arrays (y_train_flipped, flip_indices)
    
    Returns:
      - y_train_flipped: numpy array of shape (num_samples,)
      - flip_indices: numpy array of shape (num_flips,)
  """

  def __init__(self,
               X_train,
               y_train,
               flip_ratio,
               mode,
               src_class,
               target_class):
    if X_train.shape[0] != y_train.shape[0]:
      raise ValueError('X_train and y_train should have the same number of samples.')
    
    if src_class == target_class:
      raise ValueError('src_class and target_class should be different.')

    self.X_train = X_train
    self.y_train = y_train
    self.flip_ratio = np.clip(flip_ratio, 0.0, 1.0)
    self.mode = mode
    self.src_class = src_class
    self.target_class = target_class
  
  def num_of_samples(self):
    return self.X_train.shape[0]

  def num_of_flips(self):
    return math.floor(self.num_of_samples() * self.flip_ratio)
  
  @abc.abstractmethod
  def _symmetric_attack():
    raise NotImplementedError
  
  @abc.abstractmethod
  def _asymmetric_attack():
    raise NotImplementedError

  def attack(self):
    if self.mode == SYMMETRIC_MODE:
      return self._symmetric_attack()
    elif self.mode == ASYMMETRIC_MODE:
      return self._asymmetric_attack()
    else:
      raise ValueError('Unknown mode: {}'.format(self.mode))
