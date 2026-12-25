---
name: connect-kazi
description: >
  Connect this plugin to your firm's Kazi tenant and confirm it's ready. Verifies the MCP endpoint,
  walks you through the OAuth sign-in, checks that the firm has switched the MCP connector on, proves the
  link with a ping, loads your firm's house style, and writes CLAUDE.md. Use on first run, when
  CLAUDE.md is missing or has placeholders, or when the user says "connect Kazi", "set up the Kazi
  plugin", "onboard me", or wants to re-check the connection.
argument-hint: "[--redo to re-run setup] [--check-integrations to re-probe the connection only]"
---

# /connect-kazi

This is the one skill that runs before setup is complete. Every other skill in this plugin reads the
config it writes. Goal: a clean, verified connection to the firm's live Kazi data,
and a populated practice profile.

## What "connected" means

Three things must all be true before any other skill should run:

1. **Endpoint reachable** — the firm's MCP URL is set (`KAZI_MCP_URL` in Claude Code) and the Kazi MCP server
   answers.
2. **Signed in** — the user completed the OAuth authorization-code + PKCE flow against the firm's
   Keycloak (discovered automatically). The bearer token resolves to a Kazi member + role + capabilities
   server-side; the user sees only what their role permits.
3. **Connector on** — the firm has recorded its AI transfer basis, confirmed that its staff use a Claude
   business plan (Team, Enterprise or the API under commercial terms), and accepted the firm
   acknowledgement of data egress. Kazi shows the missing step in Settings → Connections → MCP; an owner
   records the first two under Settings → Connections → AI data protection. Until all three are done every
   tool answers `not_enabled`. This plugin never bypasses that.

The read-and-draft skills need only the three above. Two skills also **write** to Kazi —
`/kazi-legal-za:file-email` and `/kazi-legal-za:correspondence-digest` (correspondence filing + the
gated `propose_task`). Those additionally need:

4. **MCP write enabled** — the member's role holds **MCP write** (distinct from MCP access; owners and admins
   have both). Filing and task-proposals return `forbidden` without it. There is **no MCP endpoint
   to approve** a proposed task — approval happens only in Kazi.
   Do **not** test this by calling a write tool during onboarding (that would file something); confirm
   it on the first real `/kazi-legal-za:file-email`.

## Steps

1. **Config check.** Look for `~/.claude/plugins/config/claude-for-legal/kazi-legal-za/CLAUDE.md`. If it
   is populated (no `[PLACEHOLDER]`) and `--redo` was not passed, confirm before overwriting.

2. **Endpoint.** In Claude Code, confirm `KAZI_MCP_URL` is set (the firm's
   `https://<tenant>.heykazi.com/mcp`). If not, tell the user how to set it (see README) and run the diagnostic:

   ```
   python3 "$CLAUDE_PLUGIN_ROOT/scripts/kazi-doctor.py"
   ```

   `kazi-doctor` is an *unauthenticated* probe — it proves the server is up, OAuth-protected, and
   advertising the right Keycloak authorization server. It does **not** sign you in (the client does
   that). Report the first failing hop verbatim if it fails; do not guess past it.

3. **Sign in.** Have the user connect the `kazi` MCP server in their Claude client (`/mcp` in Claude
   Code; in Claude Desktop / claude.ai, as a custom connector with the firm's own MCP URL — see README).
   This runs the OAuth flow. Confirm by calling the **`kazi_ping`** tool. It returns only `ok`: the token
   resolved to a member with MCP access and the connector is on. It does not say who the member is.

   If `kazi_ping` returns the error code **`forbidden`**, the user is signed in but their Kazi role
   does not hold **MCP access**. Owners and admins have it; any other member needs it granted. Tell the
   user to ask their firm's Kazi admin for MCP access (Settings → Firm → Roles, through a custom role,
   or the member's capability overrides on the Team page), then run this skill again. Do not retry in
   a loop or work around it. A later `forbidden` from another tool or resource means the role lacks
   that area's permission: for example, reading `kazi://firm-profile` in step 5 needs **AI Management**,
   and filing and task proposals need **MCP write**, each granted the same way.

4. **Data egress.** Remind the user that client information, names included, will flow into their Claude
   context. Kazi masks identifiers and withholds some content, but a document opened by link arrives
   whole and unmasked. If a tool returns `not_enabled`, stop and point them to Kazi Settings → Connections
   → MCP — do not work around it.

5. **Load house style.** Read the `kazi://firm-profile` resource: `practiceAreas`, `jurisdiction`,
   `riskCalibration`, `houseStyleNotes`, `feeEstimationNotes`. These seed the practice profile. FICA posture
   and trust-account conventions are not in it: ask the user.

6. **Migration.** If a populated CLAUDE.md (no `[PLACEHOLDER]`) exists at
   `~/.claude/plugins/cache/claude-for-legal/kazi-legal-za/*/CLAUDE.md` but not at the config path, copy
   it to the config path and show what was migrated.

7. **Write config.** Write `~/.claude/plugins/config/claude-for-legal/kazi-legal-za/CLAUDE.md` (create
   parent dirs as needed) from the template, filled with: tenant endpoint, authorization server,
   signed-in member + role and what the role can see (no tool reports these: ask the user), connector
   state, and the firm house style from step 5.
   Also create/update the shared `company-profile.md` one level up if firm-level facts were learned.

8. **Confirm.** Show a summary: "Connected to <tenant> as <member> (<role>). Connector: <state>. Your
   role can see <scope>." Report **MCP write** state too: no read tool shows it, so report it as
   `⚪ not yet confirmed — confirmed on first /kazi-legal-za:file-email`
   (apply the same "only ✓ if a tool call actually succeeded" rule below — never claim write works from
   the declaration alone, and never call a write tool to probe). Then offer a first task — usually
   `/kazi-legal-za:fee-note-run` or `/kazi-legal-za:matter-brief`.

## `--check-integrations`

Re-probes the connection only (runs `kazi-doctor`, calls `kazi_ping`, re-reads `kazi://firm-profile`)
and updates `## Available integrations`, the connector line, and the MCP write-enablement line in the
config CLAUDE.md. Does not re-onboard.

When probing: only report ✓ if an MCP tool call actually **succeeded** this session. A configured but
untested connection is ⚪ with a one-line how-to. Never report ✓ from the `.mcp.json` declaration alone —
that misleads the user into thinking data is flowing when it isn't.

```
/kazi-legal-za:connect-kazi
```

```
/kazi-legal-za:connect-kazi --check-integrations
```

## Boundaries

- This skill never writes to Kazi (it only writes the local config CLAUDE.md). Most skills here are
  read-only; the two correspondence skills (`file-email`, `correspondence-digest`) make bounded,
  gated writes once MCP write is enabled — connect-kazi only *reports* that state, never exercises it.
- Never fabricate a member, role, connector, or write-enablement state — read it from a live tool call, take
  it from the user, or say it's unknown.
- If you can't reach the server or aren't signed in, say so plainly and stop. A broken connection is a
  report-up, not a thing to draft around.
