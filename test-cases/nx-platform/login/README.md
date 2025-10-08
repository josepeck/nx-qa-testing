# nx-platform — Login & Mission Upload (Smoke)

**Jira:** NX-PLAT-0001  
**Risk Areas:** Usability, Security

## Preconditions
- Deployed UI & API in test environment
- Test user credentials exist
- Clean browser profile

## Steps
1. Navigate to `/login` and sign in as **operator**.
2. Upload mission file `short-2wp.json`.
3. Refresh the Missions page.

## Expected
- Login succeeds and session persists across refresh.
- Mission appears with status **READY** in ≤ 10s.

## Evidence
![Login success banner](./assets/step-1-login-success.png "Visible ≤5s")
![Mission READY list item](./assets/step-2-mission-ready.png "READY in ≤10s")
