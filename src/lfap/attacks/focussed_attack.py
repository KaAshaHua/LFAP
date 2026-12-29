import numpy as np 
from ._base import _Attack, ASYMMETRIC_MODE

class FocussedAttack(_Attack):
  """
    Focussed attack. It was built from boundary-based attack. Only using for binary datasets.

    Args:
      - X_train: numpy array of shape (num_samples, num_features)
      - y_train: numpy array of shape (num_samples,)
      - flip_ratio: float in [0, 1]
      - src_class: any, only used in asymmetric mode
      - target_class: any, only used in asymmetric mode
      - model: sklearn model
    
    Methods:
      - num_of_samples: int
      - num_of_flips: int
      - attack: tuple of numpy arrays (y_train_flipped, flip_indices)
    
    Returns:
      - y_train_flipped: numpy array of shape (num_samples,)
      - flip_indices: numpy array of shape (num_flips,)
  """

  def __init__(self, X_train, y_train, flip_ratio, src_class, target_class, model):
    super().__init__(X_train, y_train, flip_ratio, ASYMMETRIC_MODE, src_class, target_class)
    self.model = model 
  
  def _symmetric_attack():
    raise AttributeError('Symmetric attack is not supported for focussed attack.')
  
  def _training_model(self):
    if not hasattr(self.model, 'fit'):
      raise AttributeError('Model does not have fit method.')

    self.model.fit(self.X_train, self.y_train)

    if not hasattr(self.model, 'coef_'):
      raise AttributeError('Model does not have coef_ attribute.')
    if not hasattr(self.model, 'intercept_'):
      raise AttributeError('Model does not have intercept_ attribute.')

    return self.model.coef_[0], self.model.intercept_[0]
  
  def _get_candidates(self):
    return np.where(self.y_train == self.src_class)[0]
  
  def _boundary_distance(self, idx, w, b):
    return np.abs(np.dot(w, self.X_train[idx]) + b) / np.linalg.norm(w)
  
  def _get_distances(self, w, b, candidates):
    return np.array([self._boundary_distance(idx, w, b) for idx in candidates])

  def _asymmetric_attack(self):
    w, b = self._training_model()
    candidates = self._get_candidates()  
    distances = self._get_distances(w, b, candidates)

    sorted_candidates = candidates[np.argsort(distances)]
    flip_indices = sorted_candidates[ : self.num_of_flips()]

    y_train_copy = np.copy(self.y_train)
    y_train_copy[flip_indices] = self.target_class
    return y_train_copy, flip_indices
