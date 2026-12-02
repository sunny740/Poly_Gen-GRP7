RULES = [
(('metal', 'steel', 'iron', 'sword', 'armor', 'chrome'), 0.9, 0.45),
(('rust', 'rusted', 'old', 'worn'),0.7, 0.85),
(('gold', 'golden'),
(('wood', 'wooden', 'stone', 'leather', 'cloth'),1.0, 0.30), 0.0, 0.85),
(('glass', 'crystal', 'gem', 'sapphire'),0.0, 0.15),
]
def pick_material(prompt):
  p = prompt.lower()
  metallic, rough = 0.0, 0.7
  for words, m, r in RULES:
    if any(w in p for w in words):
      metallic, rough = m, r
  return metallic, rough
