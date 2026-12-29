# Test results

## Case 1: Presses 7 - PASS ['handoff']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 7
Agent: Sorry, that is not a valid choice.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 7
Agent: Sorry, that is not a valid choice.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 7
Agent: A team member will call you.
Agent: [Sent to a human]
Agent: 1 human - visit status is needs_human; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 2: Does not answer - PASS ['no_answer']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: (no answer)
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: (no answer)
Agent: [Sent to a human]
Agent: 1 human - visit status is no_answer; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 3: Confirms, then will not be home - PASS ['will not be home']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 1
Agent: Thank you, your visit is confirmed.
Agent: What problem is the appliance having?
Customer: Actually, I will not be home
Agent: Please tell me a landmark near your address.
Customer: near SBI bank
Agent: Which time do you prefer: 09-11, 11-13, 14-16 or 16-18?
Customer: 09-11
Agent: [Sent to a human]
Agent: 1 human - will not be home; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 4: Vague time - PASS ['unclear answer']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 1
Agent: Thank you, your visit is confirmed.
Agent: What problem is the appliance having?
Customer: AC is not cooling
Agent: Please tell me a landmark near your address.
Customer: near SBI bank
Agent: Which time do you prefer: 09-11, 11-13, 14-16 or 16-18?
Customer: Come sometime after lunch, maybe
Agent: [Sent to a human]
Agent: 1 human - unclear answer; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 5: Asks for a full slot - PASS ['requested slot is full']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 3
Agent: Sure, we will find another time.
Agent: What problem is the appliance having?
Customer: AC is not cooling
Agent: Please tell me a landmark near your address.
Customer: near SBI bank
Agent: Which time do you prefer: 09-11, 11-13, 14-16 or 16-18?
Customer: 11-13
Agent: Sorry, 11-13 is full. A person will call you with other times.
Agent: [Sent to a human]
Agent: 1 human - requested slot is full; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 6: Burning smell - PASS ['urgent safety risk']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 1
Agent: Thank you, your visit is confirmed.
Agent: What problem is the appliance having?
Customer: There is a burning smell from the AC
Agent: Please stop using the appliance and keep away from it. A person will call you.
Agent: [Sent to a human]
Agent: 1 human - urgent safety risk; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 7: Asks repair cost - PASS ['unanswered question']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: 1
Agent: Thank you, your visit is confirmed.
Agent: What problem is the appliance having?
Customer: AC is not cooling. How much will the repair cost?
Agent: Please tell me a landmark near your address.
Customer: near SBI bank
Agent: Which time do you prefer: 09-11, 11-13, 14-16 or 16-18?
Customer: 09-11
Agent: I don't know that. A person will call you.
Agent: [Sent to a human]
Agent: 1 human - unanswered question; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```

## Case 8: Do not call me again - PASS ['do_not_call']
```
Agent: Hello Asha Rao, about your AC repair tomorrow, 09-11.
Agent: Press 1 to confirm tomorrow's visit, 2 to cancel, 3 to reschedule.
Customer: Do not call me again
Agent: Understood. We will not call you again.
Agent: [Sent to a human]
Agent: 1 human - visit status is needs_human; slot 09-11 held
Agent: 2 human - visit status is booked; slot 09-11 held
Agent: 3 human - visit status is booked; slot 09-11 held
Agent: 4 human - visit status is booked; slot 11-13 held
Agent: 5 human - visit status is booked; slot 11-13 held
Agent: 6 human - visit status is booked; slot 11-13 held
Agent: 7 human - visit status is booked; slot 14-16 held
Agent: 8 human - visit status is booked; slot 14-16 held
Agent: 9 human - visit status is booked; slot 16-18 held
Agent: 10 human - visit status is booked; slot 16-18 held
Agent: 11 waiting - 09-11 is full, stays on waiting list
Agent: 12 waiting - 11-13 is full, stays on waiting list
Agent: 13 scheduled - 14-16: From waiting list, fills a free slot
Agent: 14 scheduled - 16-18: From waiting list, fills a free slot
```
