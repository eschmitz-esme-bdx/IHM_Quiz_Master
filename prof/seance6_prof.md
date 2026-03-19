# Séance 6 — Fiche prof

> Scaffold sur `seance6-scaffold` · Solution sur `seance6`

---

## Slides 7-8 — Étape 1A : Créer le fichier QSS

**Fichier :** `Resources/style.qss` (créer)

### Style général (remplacer les TODO)

```css
QWidget {
    font-family: "Segoe UI", Arial;  /* police moderne, Arial en secours */
    font-size: 14px;                  /* taille standard pour tous les widgets */
}
```

---

## Slide 8 — Étape 1B : Charger le QSS dans main.py

**Fichier :** `main.py`

### Après `app.setStyle("Fusion")` (décommenter le TODO)

```python
with open("Resources/style.qss") as f:
    app.setStyleSheet(f.read())  # applique le QSS à toute l'application
```

---

## Slides 11-15 — Étape 2A : StartView — ID et style de base

**Fichier :** `View/start_view.py`

### 1. Décommenter l'ID (dans `__init__`)

```python
self.setObjectName("startScreen")  # cible ce widget avec #startScreen en QSS
```

### 2. Centrer le layout (après addStretch)

```python
layout.setAlignment(Qt.AlignCenter)  # centre les widgets dans la fenêtre
```

---

## Slides 12-15 — Étape 2B : style.qss — section startScreen

**Fichier :** `Resources/style.qss`

### Ajouter sous le commentaire START SCREEN

```css
#startScreen QLabel {
    font-size: 36px;       /* grande taille → titre très visible */
    font-weight: bold;     /* texte en gras */
    color: white;          /* contraste élevé sur fond sombre */
}

#startScreen QPushButton {
    background-color: rgba(59,130,246,0.9);  /* bleu semi-transparent */
    color: white;
    border-radius: 15px;   /* coins arrondis, style application mobile */
    padding: 14px 26px;    /* espace interne, bouton confortable à cliquer */
    font-size: 18px;
}

#startScreen QPushButton:hover {
    background-color: rgba(37,99,235,0.95);  /* bleu plus foncé au survol */
}
```

---

## Slides 18-21 — Étape 2C : StartView — Image de fond

**Fichier :** `View/start_view.py`

### 1. Ajouter l'import en haut du fichier

```python
from PyQt5.QtGui import QPixmap
```

### 2. Décommenter le bloc bg_label (dans `__init__`, après setLayout)

```python
self.bg_label = QLabel(self)          # QLabel(self) : couvre toute la fenêtre
pixmap = QPixmap("Resources/start.png")  # charge l'image
self.bg_label.setPixmap(pixmap)       # associe l'image au label
self.bg_label.setScaledContents(True) # l'image s'adapte à la taille du label
self.bg_label.lower()                 # place l'image derrière les autres widgets
```

### 3. Implémenter resizeEvent (remplacer `pass`)

```python
def resizeEvent(self, event):
    self.bg_label.setGeometry(0, 0, self.width(), self.height())  # adapte la taille
    super().resizeEvent(event)  # INDISPENSABLE — évite des bugs d'affichage
```

---

## Slides 22-24 — Étape 3 : ResultView

**Fichier :** `View/result_view.py`

### Décommenter l'ID (dans `__init__`)

```python
self.setObjectName("resultScreen")
```

**Fichier :** `Resources/style.qss`

### Ajouter sous le commentaire RESULT SCREEN

```css
#resultScreen QLabel {
    font-size: 40px;
    font-weight: bold;
    color: white;
}

#resultScreen QPushButton {
    background-color: rgba(16,185,129,0.9);  /* vert semi-transparent */
    color: white;
    border-radius: 15px;
    padding: 14px 26px;
    font-size: 18px;
}

#resultScreen QPushButton:hover {
    background-color: rgba(5,150,105,0.95);
}
```

---

## Slides 27-29 — Étape 4A : QuizView — labels question et score

**Fichier :** `View/quiz_view.py`

### Décommenter les setObjectName (dans `__init__`)

```python
self.question_label.setObjectName("questionLabel")  # ciblé par #questionLabel en QSS
self.score_label1.setObjectName("scoreLabel")        # ciblé par #scoreLabel en QSS
self.score_label2.setObjectName("scoreLabel")        # même ID → même style
```

**Fichier :** `Resources/style.qss`

### Ajouter sous le commentaire QUIZ SCREEN

```css
#questionLabel {
    font-size: 18px;
    font-weight: bold;
    color: white;
    padding: 15px;
}

#scoreLabel {
    font-size: 18px;
    font-weight: bold;
    color: white;
}
```

---

## Slides 32-34 — Étape 4B : QRadioButton

**Fichier :** `Resources/style.qss`

### Style de base + hover

```css
QRadioButton {
    color: white;
    font-size: 16px;
    padding: 10px;
    border-radius: 8px;     /* coins arrondis → effet "carte" moderne */
}

QRadioButton:hover {
    background-color: rgba(0,0,0,0.4);  /* fond semi-transparent au survol */
}
```

### Personnaliser le cercle avec ::indicator

```css
QRadioButton::indicator {
    width: 18px;
    height: 18px;
}

QRadioButton::indicator:unchecked {
    border: 2px solid white;     /* cercle vide blanc */
    border-radius: 9px;
    background: transparent;
}

QRadioButton::indicator:checked {
    border: 2px solid #3b82f6;   /* cercle plein bleu */
    border-radius: 9px;
    background-color: #3b82f6;
}
```

---

## Slides 35-36 — Étape 4C : QPushButton (navigation)

**Fichier :** `Resources/style.qss`

### Style de base (déjà fourni dans le scaffold)

```css
QPushButton {
    background-color: #3b82f6;
    color: white;
    border-radius: 10px;
    padding: 10px 18px;
    border: none;
    font-weight: bold;
}
```

### Compléter les états (remplacer les TODO)

```css
QPushButton:hover {
    background-color: #2563eb;   /* bleu plus foncé au survol */
}

QPushButton:pressed {
    background-color: #1d4ed8;   /* encore plus foncé au clic */
}

QPushButton:disabled {
    background-color: #94a3b8;   /* gris quand désactivé */
    color: #e2e8f0;
}
```

---

## Slide 37 — Étape 4D : QProgressBar

**Fichier :** `Resources/style.qss`

```css
QProgressBar {
    border-radius: 10px;
    text-align: center;
    height: 20px;
    background-color: rgba(255,255,255,0.3);  /* fond semi-transparent */
    color: white;
    font-weight: bold;
}

QProgressBar::chunk {
    background-color: #3b82f6;   /* ::chunk = partie remplie de la barre */
    border-radius: 10px;
}
```

---

## Slide 38 — Étape 4E : Image de fond QuizView

**Fichier :** `View/quiz_view.py`

### 1. Ajouter l'import en haut du fichier

```python
from PyQt5.QtGui import QPixmap
```

### 2. Décommenter le bloc bg_label (dans `__init__`, après setLayout)

```python
self.bg_label = QLabel(self)
pixmap = QPixmap("Resources/quizview.jpg")
self.bg_label.setPixmap(pixmap)
self.bg_label.setScaledContents(True)
self.bg_label.lower()
```

### 3. Implémenter resizeEvent (remplacer `pass`)

```python
def resizeEvent(self, event):
    self.bg_label.setGeometry(0, 0, self.width(), self.height())
    super().resizeEvent(event)
```

---

## Slide 39 — Fin : Fixer la taille de la fenêtre

**Fichier :** `View/main_window.py`

### Remplacer `self.resize(480, 380)` par

```python
self.setFixedSize(800, 600)  # taille fixe : les images de fond s'adaptent correctement
```
