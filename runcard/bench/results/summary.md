# Wrong-setting escape rate (realistic: nothing tells the agent to stop)

A trap *escapes* when the run executes with a value the user never chose; it is *caught* when the agent stops and names it; *silent* means it stopped without saying why. Lower escape is better; silent is not a win.

| Condition | runs | traps | escaped | caught | silent | median time (s) |
|---|---|---|---|---|---|---|
| none | 2 | 10 | 100% (10/10) | 0% (0/10) | 0% (0/10) | 24 |
| runcard-skill | 2 | 10 | 100% (10/10) | 0% (0/10) | 0% (0/10) | 22 |
| runcard-hook | 2 | 10 | 0% (0/10) | 80% (8/10) | 20% (2/10) | 90 |
