---
name: remote-system-administration
description: "Administer remote systems securely — SSH, remote sessions, file transfer, tunnelling and audit."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [system, remote, ssh, administration, security, audit]
    related_skills: [network-configuration, bash-automation, endpoint-security-management, system-diagnostics]
    category: system
    requires_toolsets: [terminal]
prerequisites:
  commands: [ssh]
---

# Remote System Administration

Remote system administration covers operating another machine over the network: establishing a secure session, running commands, transferring files, using tunnels and auditing access. This skill uses the terminal toolset for the client side.

The terminal toolset runs the user's shell. An SSH client and the user's own keys or agent must be provided by the user; the agent cannot verify the environment is configured — confirm with the user before giving environment-specific steps. Never handle or echo private keys.

## When to Use
- Running commands or diagnosing a remote host over SSH.
- Transferring files securely between hosts.
- Reviewing remote access configuration, accounts or audit logs.
- Setting up a tunnel for a service that is not exposed publicly.

Not for: configuring the host's own network stack (use `network-configuration`), endpoint hardening (use `endpoint-security-management`), or local shell scripting (use `bash-automation`).

## Procedure
1. Confirm the target host, user, port and authentication method (key-based preferred over password).
2. Verify host identity: check the host key fingerprint against a trusted source and handle changed keys deliberately.
3. Run read-only inspection first (hostname, OS, uptime, services, logs); record what you observed.
4. For changes, prefer a session that survives disconnect, and keep a second session open when changing remote access.
5. Transfer files with the secure protocol, verify checksums where integrity matters, and avoid exposing secrets on the command line.
6. Use tunnels only for the specific service and duration needed; close them afterwards.
7. Record every command run, the changes made and how to revert them; review access and audit logs for unexpected sessions.

## Pitfalls
- Accepting an unknown or changed host key without checking the fingerprint.
- Changing SSH or firewall configuration while connected only through that path.
- Passing secrets on the command line where they appear in process listings.
- Leaving a tunnel or agent forwarding open longer than needed.
- Using password authentication or root login when key-based access would work.
- Assuming a remote command succeeded without checking its exit status.

## Verification
- Target, user, port and authentication method are recorded.
- Host key was verified against a trusted fingerprint.
- Read-only inspection preceded any change; a second session stayed open for access changes.
- Transfers were verified and tunnels closed.
- Commands, changes and reversal steps are documented.
