**Dica 3: como resolver.** Ponha `random_state=0` nos dois:
`train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)` e
`RandomForestClassifier(n_estimators=100, min_samples_leaf=3, n_jobs=-1, random_state=0)`.
Rode duas vezes para ver o mesmo número e `make conferir c=j3`.
