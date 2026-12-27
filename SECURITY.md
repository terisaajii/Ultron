# ULTRON Security Baseline

This document records the minimum safety rules for developing and running ULTRON. The dashboard can issue workstation commands, access clipboard data, receive files, and connect a phone microphone/camera. Treat it as a privileged local application.

## Safe-by-default operating rules

1. Run ULTRON on a trusted computer and a trusted private network only.
2. Do not port-forward the dashboard, expose it to the public internet, or run it on public Wi-Fi.
3. Never commit `config/api_keys.json`, API tokens, device tokens, session keys, certificates, private keys, or personal memory databases.
4. Review every remote-control action before enabling it. Destructive file operations, purchases, sending messages, account changes, and security-setting changes must require a separate, explicit confirmation.
5. Keep file uploads in a dedicated folder. Do not automatically execute uploaded files.
6. Revoke paired devices when a phone or computer is no longer trusted.
7. Use a unique local TLS certificate for each installation. A self-signed certificate still requires users to verify that they are connecting to their own machine.

## Dashboard security review notes

The current dashboard implementation contains privileged endpoints for command dispatch, clipboard access, file upload/download, phone vision, and PC control. Authentication tokens are held in the running server process and the browser stores session/device tokens. The dashboard also contains custom AES-CBC payload encryption; this should not be treated as a replacement for authenticated TLS because CBC alone does not provide message integrity.

The dashboard server includes platform-specific firewall configuration code intended to enable remote phone access. Before using remote access, inspect that behavior and make any firewall/network changes only after the user explicitly opts in. Do not broaden a network profile from Public to Private automatically.

## Development checklist

- [ ] Bind to loopback by default; LAN access is an explicit opt-in.
- [ ] Never change firewall rules or network profiles without a clear confirmation.
- [ ] Require authenticated TLS for LAN sessions.
- [ ] Add rate limits and short expirations to pairing/login flows.
- [ ] Add token revocation and logout controls.
- [ ] Validate upload size, file type, and destination; never execute uploads.
- [ ] Require confirmation for high-impact workstation actions.
- [ ] Add automated tests for authentication and authorization on every privileged endpoint.
- [ ] Keep secrets and personal data out of logs and Git.

## Reporting a vulnerability

Do not publish API keys, session tokens, private files, or exploit details in an issue. Report security concerns privately to the repository owner.
