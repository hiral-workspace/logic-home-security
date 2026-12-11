# Logic-Based Home Security System

## Objective
Design a rule-based home security system using propositional logic and forward chaining to infer events and decide whether to trigger an alarm.

## Propositional Symbols (10)
- `motion`: Motion detected
- `night`: Night time
- `door_open`: Door is open
- `window_open`: Window is open
- `smoke`: Smoke detected
- `pet_detected`: Pet detected in the house
- `suspicious`: Suspicious activity inferred
- `intrusion`: Intrusion inferred
- `fire`: Fire inferred
- `alarm_triggered`: Alarm state inferred

## Logical Rules (8)
- Rule 1: IF motion AND night THEN suspicious
- Rule 2: IF door_open AND night THEN suspicious
- Rule 3: IF window_open AND night THEN suspicious
- Rule 4: IF suspicious AND NOT pet_detected THEN intrusion
- Rule 5: IF intrusion THEN alarm_triggered
- Rule 6: IF smoke THEN fire
- Rule 7: IF fire THEN alarm_triggered
- Rule 8: IF door_open AND window_open THEN suspicious

## Forward Chaining Flow
1. Start with initial sensor/environment facts.
2. Check each rule's `if_all` and `if_not` conditions against current facts.
3. If satisfied and `then` fact is not already present, add the new fact and record it in the sequence.
4. Repeat until a full pass adds no new facts.
5. Output `"Alarm triggered"` if `alarm_triggered` is inferred, otherwise `"No alarm"`.

## Test Scenarios & Results
1. **All Clear** (`[]`) -> Sequence: `[]` -> Decision: `No alarm`
2. **Intrusion Attempt** (`['motion', 'night', 'door_open']`) -> Sequence: `['suspicious', 'intrusion', 'alarm_triggered']` -> Decision: `Alarm triggered`
3. **Fire Detection** (`['smoke']`) -> Sequence: `['fire', 'alarm_triggered']` -> Decision: `Alarm triggered`
4. **False Positive Case** (`['motion', 'night', 'pet_detected']`) -> Sequence: `['suspicious']` -> Decision: `No alarm`