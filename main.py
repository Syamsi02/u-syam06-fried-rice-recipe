"""Write the fried rice recipe entry to /output/entry.txt (pure stdlib)."""

ENTRY = """GOLDEN SALTED-EGG FRIED RICE — 2 cups day-old cold jasmine rice.
Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp Shaoxing wine, 1/2 tsp sugar, pinch white pepper. Protein: 2 salted egg yolks, steamed 8 min, mashed; 80g lap cheong, diced. Veg: 60g charred sweetcorn, 2 spring onions. Egg: 1, beaten. Aromatics: 3 garlic cloves, sliced; 1 tbsp brown butter; 1 tsp chilli oil.
Wok on high till smoking. Fry lap cheong 2 min till crisp. Garlic 20 sec, then butter — foam nutty, 30 sec. Push aside, scramble egg 30 sec. Add rice, press flat, leave 40 sec to char. Sauce round the wok edge, toss 1 min. Fold in yolk and corn, toss 1 min till gold. Off heat, stir in spring onions and chilli oil.
Variations: (1) Veggie — smoked tofu and shiitake for the lap cheong. (2) Breakfast — diced Spam and kimchi, no corn.
Tips: (1) Cold day-old rice only — warm rice steams and clumps. (2) Never crowd the wok; cook in batches if doubled. (3) Sauce on the hot wok edge, never on rice, so it caramelises, not sogs."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.strip()

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
