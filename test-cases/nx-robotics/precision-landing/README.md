# nx-robotics — Precision Landing (Safety Smoke)

**Jira:** NX-ROBO-0105  
**Risk Areas:** Safety, Reliability

## Preconditions
- SITL running with docking world
- RTK valid; wind seed = 42
- Battery drain profile configured

## Steps
1. Start mission with final waypoint over dock.
2. Induce minor centering offset.
3. Observe landing retries until threshold.

## Expected
- Retries are bounded.
- On repeated failure or low-battery threshold, set `LANDING_TIMEOUT` and transition to **safe abort**.

## Evidence
![Landing trace seed=42](./assets/trace-seed-42.png "Retries bounded")
