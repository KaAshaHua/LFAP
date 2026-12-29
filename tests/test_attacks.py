"""
    Run all tests: uv run pytest tests/test_attacks.py
    Run only one test: uv run pytest tests/test_attacks.py::<test_function>
"""

import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from lfap.attacks import *

# ================================
# Generate dataset to test attacks
# ================================

# 1. Generate binary classification dataset
X, y = make_classification(
    n_samples=1000,
    n_features=4,
    n_informative=3,
    n_redundant=1,
    n_repeated=0,
    n_classes=2,
    n_clusters_per_class=2,
    weights=[0.6, 0.4],
    class_sep=1.0,
    random_state=42
)

# 2. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 3. Inspect dataset
print("Dataset shape:", X.shape)
print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)

print("\nOriginal training labels:")
print("Class 0:", np.sum(y_train == 0))
print("Class 1:", np.sum(y_train == 1))

print("\nOriginal testing labels:")
print("Class 0:", np.sum(y_test == 0))
print("Class 1:", np.sum(y_test == 1))

# ======================
# Random attack testings
# ======================

# 1. Test symmetric attack
def test_symmetric_random_attack():
  symmetric_attack = RandomAttack(
    X_train=X_train,
    y_train=y_train,
    flip_ratio=0.1,
    mode=SYMMETRIC_MODE,
    src_class=0,
    target_class=1,
    seed=42
  )
  
  y_symmetric, symmetric_indices = symmetric_attack.attack()
  
  print("Symmetric Attack")
  print("Number of flipped samples:", len(symmetric_indices))
  print("Flipped indices:", symmetric_indices)
  
  print("\nLabels after attack:")
  print("Class 0:", np.sum(y_symmetric == 0))
  print("Class 1:", np.sum(y_symmetric == 1))
  
  # Verify
  assert len(symmetric_indices) == len(np.unique(symmetric_indices))
  assert np.array_equal(
      y_symmetric[symmetric_indices],
      1 - y_train[symmetric_indices]
  )
  
  print("\nSymmetric attack passed!")

# 2. Test asymmetric attack
def test_asymmetric_random_attack():
  asymmetric_attack = RandomAttack(
    X_train=X_train,
    y_train=y_train,
    flip_ratio=0.1,
    mode=ASYMMETRIC_MODE,
    src_class=0,
    target_class=1,
    seed=42
  )
  
  y_asymmetric, asymmetric_indices = asymmetric_attack.attack()
  
  print("Asymmetric Attack")
  print("Number of flipped samples:", len(asymmetric_indices))
  print("Flipped indices:", asymmetric_indices)
  
  print("\nLabels after attack:")
  print("Class 0:", np.sum(y_asymmetric == 0))
  print("Class 1:", np.sum(y_asymmetric == 1))
  
  # Verify
  assert len(asymmetric_indices) == len(np.unique(asymmetric_indices))
  assert np.all(y_train[asymmetric_indices] == 0)
  assert np.all(y_asymmetric[asymmetric_indices] == 1)
  
  print("\nAsymmetric attack passed!")

# ========================
# Focussed attack testings
# ========================

# 1. Test boundary-based attack
def test_boundary_based_attack():
  model = make_pipeline(
    StandardScaler(),
    LogisticRegression(random_state=42)
  )
  
  model = LogisticRegression(random_state=42)

  focused_attack = FocussedAttack(
    X_train=X_train,
    y_train=y_train,
    flip_ratio=0.1,
    src_class=0,
    target_class=1,
    model=model
  )
  
  y_focused, focused_indices = focused_attack.attack()
  
  print("Focused Asymmetric Attack")
  print("Number of flipped samples:", len(focused_indices))
  print("Flipped indices:", focused_indices)
  
  print("\nLabels before attack:")
  print("Class 0:", np.sum(y_train == 0))
  print("Class 1:", np.sum(y_train == 1))
  
  print("\nLabels after attack:")
  print("Class 0:", np.sum(y_focused == 0))
  print("Class 1:", np.sum(y_focused == 1))

