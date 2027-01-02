# Escale IPTV relay (Render)

This service is an authenticated HTTPS bridge between the static Escale site and an IPTV provider that only exposes HTTP. It is deliberately separate from GitHub Pages.

## Deploy

1. In Render, choose **New → Blueprint** and connect `kosovo007/tesla-kosovo`.
2. Render detects `render.yaml`. Create the service.
3. In the service environment settings, set:
   - `IPTV_PLAYLIST_URL`: the provider's full M3U Plus URL. Enter it only in Render's private environment settings, never in GitHub.
   - `IPTV_ALLOWED_HOSTS`: comma-separated hostnames used by the playlist and its stream/CDN URLs. Start with the hostname of the M3U URL. Add only provider/CDN hostnames you trust.
   - `IPTV_RELAY_TOKEN`: keep the generated secret, or replace it with a long random value.
4. Deploy and open `https://<service>.onrender.com/health`. It should report `configured: true`.
5. The authenticated playlist endpoint is `/playlist`; stream and HLS segment URLs are rewritten through the authenticated `/proxy` endpoint.

## Security and limitations

- Never commit the provider URL, username, password, or relay token. The provider URL belongs only in Render environment variables.
- The relay token must be entered locally in the Escale player by its owner; it must not be embedded in the public website JavaScript.
- The relay is restricted to the explicitly configured host allowlist to reduce SSRF/open-proxy abuse.
- Provider traffic from Render to the provider remains HTTP if the provider only supports HTTP. HTTPS protects the Tesla-to-Render connection, not the upstream leg.
- Some providers use separate CDN hostnames, redirects, DRM, or formats/codecs that a browser cannot play. Add only confirmed CDN hostnames and test a channel before assuming compatibility.
- Do not share the relay URL/token. Rotate the provider password previously disclosed in chat before configuring this service.
- This is a first infrastructure scaffold. The Escale front-end has not yet been wired to this service; no IPTV playback is claimed until that integration and an actual stream test are complete.
