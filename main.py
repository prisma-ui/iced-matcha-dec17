import os

RECIPE = """Iced Matcha Latte
4 g ceremonial matcha, 60 g water at 75°C, 12 g honey, 170 g cold milk, 100 g ice.
1. Sift matcha into a bowl. Add 20 g water; whisk to a smooth paste.
2. Add remaining 40 g water; whisk in a W motion 20 seconds until frothy.
3. Stir in honey until dissolved.
4. Fill a glass with ice and milk. Pour matcha slowly over a spoon for clean layers; stir to drink.
Tip: keep water at 75°C, never boiling — hotter water makes matcha bitter, 75°C keeps it sweet and vivid."""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(RECIPE + '\n')
