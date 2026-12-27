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

The dashboard exposes privileged endpoints for command dispatch, clipboard access, file upload/download, phone vision, and PC control. Authentication tokens are held in the running server process and browser session/device storage. Custom AES-CBC payload encryption is not a replacement for authenticated TLS because CBC alone does not provide message integrity.

The dashboard now binds to loopback by default. Optional LAN mode requires the explicit environment variable `ULTRON_ALLOW_LAN=1`. ULTRON does not automatically edit firewall rules or change a Windows network profile. LAN mode should only be enabled on a trusted private network, with a narrow firewall rule configured deliberately by the user. Do not port-forward these dashboard ports.

## Development checklist

- [x] Bind to loopback by default; LAN access is an explicit opt-in.
- [x] Never change firewall rules or network profiles automatically.
- [ ] Require authenticated TLS for LAN sessions and replace custom CBC-only protection with authenticated encryption.
- [x] Add per-client PIN-login throttling, eight-hour session-token expiry, and 30-day paired-device expiry.
- [x] Add bearer-token logout and revoke-all-paired-devices/session controls.
- [x] Enforce a 50 MB upload limit, sanitized filenames, and exclusive file creation; uploads are stored, never executed.
- [ ] Add content-type/file-signature validation and upload/download authorization tests.
- [x] Require confirmation before file deletion and ULTRON shutdown.
- [ ] Audit and gate remaining high-impact workstation actions.
- [ ] Add automated tests for authentication and authorization on every privileged endpoint.
- [ ] Keep secrets and personal data out of logs and Git.

## Reporting a vulnerability

Do not publish API keys, session tokens, private files, or exploit details in an issue. Report security concerns privately to the repository owner.
