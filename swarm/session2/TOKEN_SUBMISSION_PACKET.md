# NRP Jobs route: token submission packet

Study: LAYA. Route: Amendment 17 full split, run through NRP Jobs.
Cost of this packet: $0. Desk work only.
This packet describes a submission. It does not perform one.
No token value is written, generated, guessed, or stored in this packet.

## (a) What is broken today

As of 2026-11-27, every authenticated call through the NRP JupyterHub connector returned 403, so no Hub API operation is verified yet. The connector doc at `~/workspace/custom-connectors/custom.nrp-jupyterhub/CONNECTOR.md` records why: the registered setup in that doc uses the placement `custom_header:Authorization`, but the stored credential entry read back with its placement saved as a custom header named "Authorizatioo", which the hub ignores, so the hub never sees an Authorization header. The connector file `~/workspace/custom-connectors/custom.nrp-jupyterhub/connector.yaml` holds only the connector id, title, and description, and holds no header name at all. The helper `bin/hub.py` in the same connector folder calls the base URL `https://jupyterhub-west.nrp-nautilus.io` and offers three read operations only: `user`, `whoami`, and `serverapi`. A fix is not a code edit. The doc states that a mismatch like this is a broken registration that only a fresh submission through a corrected setup page can rewrite.

## (b) Exactly what the owner side submission is

1. Sign in to the JupyterHub at jupyterhub-west.nrp-nautilus.io as the account owner, account `rh43950n@pace.edu`.
2. On the JupyterHub token page for that account, request a new token with default or inherited scopes only. Never request admin scopes.
3. Do not use the auto created server token whose note reads Server at /user/rh43950n@pace.edu/. The connector doc says that token only covers posting activity and reaching that one server.
4. Store the new token in the connector through the approved credential flow only. The header name must be spelled exactly "Authorization". JupyterHub reads the token from the Authorization header in the form: the word token, one space, then the token value. The stored credential is that whole header value, entered in that form on the secure page.
5. No token value goes in chat, in this packet, in a file, in a command, or in a log.

## (c) Verification step that must follow before any reliance

Token based hub control is not claimed until a first call is verified.

After the submission, run one read only API call through the connector and record the result in this study record before any reliance on the token route. The connector doc names this first check:

```text
python3 ~/workspace/custom-connectors/custom.nrp-jupyterhub/bin/hub.py whoami
```

That call reads the token owner model at `GET /hub/api/user`. A `hub.py user` read, which reads the user model and server state, is also a read only check. Record the date, the call used, the status returned, and whether the owner model came back. If the call returns 401 or 403, check the request first: confirm the helper attached the credential, that the host is registered, and that the placement and scopes match. Only when a request that carried the credential is still rejected should a fresh submission through the approved flow be made.

Until that first verified call is recorded, hub work runs through the signed in browser session, as it does today.

## (d) What it unblocks

It unblocks the NRP Jobs route for the Amendment 17 full split run.

The full split is prepared and unrun at `~/workspace/misinfo_run/v2_probe/fullsplit_run/`. Its run plan records 70,635 train items plus 204 tune items, with scripts, item files, and scan maps already built and compile checked. Jobs run to completion while interactive pods are time limited, so the full split belongs on Jobs, not on an interactive pod that can be stopped or culled mid run. Long work also belongs in Jobs with a namespace persistent volume claim, not in the hub home volume, which starts at 5 GB.

## (e) What it does not do

- It does not authorize admin scopes. The request is for default or inherited scopes only.
- It does not move any existing work. No pod, server, file, or run changes as part of this submission.
- It does not start the full split. The full split still needs its own go order after the token verifies.
- It does not claim token based hub control in advance. That claim waits for the verified first call in section (c).

## Sources checked for this packet

- `~/workspace/custom-connectors/custom.nrp-jupyterhub/CONNECTOR.md`
- `~/workspace/custom-connectors/custom.nrp-jupyterhub/connector.yaml`
- `~/workspace/custom-connectors/custom.nrp-jupyterhub/bin/hub.py`
- `swarm/mistakes.md`, entry "Hub token stored with a misspelled header name (2026-11-27)"
- `CLAUDE.md`, open decision line on the hub API token page, corrected page sent 2026-11-27 and unsubmitted
- `~/workspace/misinfo_run/v2_probe/fullsplit_run/RUN_PLAN.md`
