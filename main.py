# 10 Propositional Symbols (sensors aur events)
symbols = [
    "motion",
    "night",
    "door_open",
    "window_open",
    "smoke",
    "pet_detected",
    "suspicious",
    "intrusion",
    "fire",
    "alarm_triggered",
]
# 8 Logical Rules (IF ... THEN ...)
rules = [
    {"name": "Rule 1", "if_all": ["motion", "night"], "if_not": [], "then": "suspicious"},
    {"name": "Rule 2", "if_all": ["door_open", "night"], "if_not": [], "then": "suspicious"},
    {"name": "Rule 3", "if_all": ["window_open", "night"], "if_not": [], "then": "suspicious"},
    {"name": "Rule 4", "if_all": ["suspicious"], "if_not": ["pet_detected"], "then": "intrusion"},
    {"name": "Rule 5", "if_all": ["intrusion"], "if_not": [], "then": "alarm_triggered"},
    {"name": "Rule 6", "if_all": ["smoke"], "if_not": [], "then": "fire"},
    {"name": "Rule 7", "if_all": ["fire"], "if_not": [], "then": "alarm_triggered"},
    {"name": "Rule 8", "if_all": ["door_open", "window_open"], "if_not": [], "then": "suspicious"},
]
def forward_chaining(initial_facts, rules):
    facts = list(initial_facts)   # shuruati facts ki copy
    sequence = []                 # inferred facts ka order store karne ke liye

    while True:
        added_new = False

        for rule in rules:
            target = rule["then"]

            # Agar ye fact pehle se list mein hai to dobara add nahi karenge
            if target in facts:
                continue

            # Check karo ki "if_all" ke saare facts maujood hain ya nahi
            all_true = True
            for item in rule["if_all"]:
                if item not in facts:
                    all_true = False
                    break

            # Check karo ki "if_not" ke facts maujood NA ho
            not_true = True
            for item in rule["if_not"]:
                if item in facts:
                    not_true = False
                    break

            # Agar dono condition sahi hain to naya fact jodo
            if all_true and not_true:
                facts.append(target)
                sequence.append(target)
                added_new = True

        # Agar is poore round mein koi naya fact nahi mila to loop rok do
        if not added_new:
            break

    if "alarm_triggered" in facts:
        decision = "Alarm triggered"
    else:
        decision = "No alarm"

    return sequence, decision
scenarios = [
    ("All Clear", []),
    ("Intrusion Attempt", ["motion", "night", "door_open"]),
    ("Fire Detection", ["smoke"]),
    ("False Positive Case", ["motion", "night", "pet_detected"]),
]

for title, start_facts in scenarios:
    seq, final_decision = forward_chaining(start_facts, rules)
    print("Scenario:", title)
    print("Initial Facts:", start_facts)
    print("Inferred Sequence:", seq)
    print("Final Decision:", final_decision)
    print("-" * 35)