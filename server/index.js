"use strict";

const http = require("node:http");
const https = require("node:https");
const { URL } = require("node:url");

const PORT = Number(process.env.PORT || 3000);
const PLAYLIST_URL = process.env.IPTV_PLAYLIST_URL || "";
const TOKEN = process.env.IPTV_RELAY_TOKEN || "";
const ALLOWED_HOSTS = new Set(
  (process.env.IPTV_ALLOWED_HOSTS || "")
    .split(",")
    .map((host) => host.trim().toLowerCase())
    .filter(Boolean)
);
const CORS_ORIGIN = process.env.CORS_ORIGIN || "https://kosovo007.github.io";

function send(res, status, body, type = "application/json; charset=utf-8") {
  res.writeHead(status, {
    "content-type": type,
    "cache-control": "no-store",
    "x-content-type-options": "nosniff"
  });
  res.end(body);
}

function authorized(req) {
  return Boolean(TOKEN) && req.headers.authorization === `Bearer ${TOKEN}`;
}

function setCors(req, res) {
  const origin = req.headers.origin;
  if (origin && origin === CORS_ORIGIN) {
    res.setHeader("access-control-allow-origin", CORS_ORIGIN);
    res.setHeader("vary", "Origin");
    res.setHeader("access-control-allow-headers", "Authorization, Range");
    res.setHeader("access-control-allow-methods", "GET, HEAD, OPTIONS");
    res.setHeader("access-control-expose-headers", "Content-Length, Content-Range, Accept-Ranges");
  }
}

function parseUpstream(raw, base) {
  let url;
  try {
    url = new URL(raw, base);
  } catch {
    return null;
  }
  if (!["http:", "https:"].includes(url.protocol)) return null;
  if (!ALLOWED_HOSTS.has(url.hostname.toLowerCase())) return null;
  if (url.username || url.password) return null;
  return url;
}

function relayPath(url) {
  return `/proxy?u=${encodeURIComponent(url.toString())}`;
}

function rewritePlaylist(body, baseUrl) {
  return body.split(/\r?\n/).map((line) => {
    const trimmed = line.trim();
    if (!trimmed) return line;

    if (trimmed.startsWith("#")) {
      return line.replace(/URI="([^"]+)"/g, (_match, uri) => {
        const resolved = parseUpstream(uri, baseUrl);
        return resolved ? `URI="${relayPath(resolved)}"` : `URI="${uri}"`;
      });
    }

    const resolved = parseUpstream(trimmed, baseUrl);
    return resolved ? relayPath(resolved) : line;
  }).join("\n");
}

async function requestUpstream(url, req, res) {
  const transport = url.protocol === "https:" ? https : http;
  const headers = { "user-agent": "Escale-IPTV-Relay/1.0", accept: req.headers.accept || "*/*" };
  if (req.headers.range) headers.range = req.headers.range;

  const upstream = transport.request(url, { method: req.method, headers }, (response) => {
    const type = String(response.headers["content-type"] || "");
    const isPlaylist = /mpegurl|vnd\.apple\.mpegurl/i.test(type) || /\.m3u8?(?:$|\?)/i.test(url.pathname);
    const status = response.statusCode || 502;

    if (isPlaylist && status >= 200 && status < 300 && req.method !== "HEAD") {
      let data = "";
      response.setEncoding("utf8");
      response.on("data", (chunk) => { data += chunk; });
      response.on("end", () => {
        const rewritten = rewritePlaylist(data, url);
        send(res, status, rewritten, "application/vnd.apple.mpegurl; charset=utf-8");
      });
      response.on("error", () => send(res, 502, "Upstream playlist read failed", "text/plain; charset=utf-8"));
      return;
    }

    const forwarded = {};
    for (const key of ["content-type", "content-length", "content-range", "accept-ranges"]) {
      if (response.headers[key]) forwarded[key] = response.headers[key];
    }
    forwarded["cache-control"] = "no-store";
    forwarded["x-content-type-options"] = "nosniff";
    res.writeHead(status, forwarded);
    response.pipe(res);
  });

  upstream.setTimeout(30000, () => upstream.destroy(new Error("Upstream timeout")));
  upstream.on("error", () => {
    if (!res.headersSent) send(res, 502, "IPTV upstream unavailable", "text/plain; charset=utf-8");
    else res.destroy();
  });
  upstream.end();
}

const server = http.createServer((req, res) => {
  setCors(req, res);
  if (req.method === "OPTIONS") {
    res.writeHead(204);
    res.end();
    return;
  }

  const pathname = new URL(req.url, "http://localhost").pathname;
  if (pathname === "/health") {
    send(res, 200, JSON.stringify({ ok: true, configured: Boolean(PLAYLIST_URL && TOKEN && ALLOWED_HOSTS.size) }));
    return;
  }

  if (!["GET", "HEAD"].includes(req.method)) {
    send(res, 405, "Method not allowed", "text/plain; charset=utf-8");
    return;
  }
  if (!authorized(req)) {
    send(res, 401, "Unauthorized", "text/plain; charset=utf-8");
    return;
  }
  if (!PLAYLIST_URL || !ALLOWED_HOSTS.size) {
    send(res, 503, "Relay is not configured", "text/plain; charset=utf-8");
    return;
  }

  if (pathname === "/playlist") {
    const url = parseUpstream(PLAYLIST_URL, PLAYLIST_URL);
    if (!url) {
      send(res, 500, "Invalid playlist configuration", "text/plain; charset=utf-8");
      return;
    }
    requestUpstream(url, req, res);
    return;
  }

  if (pathname === "/proxy") {
    const requested = new URL(req.url, "http://localhost").searchParams.get("u");
    const url = requested && parseUpstream(requested, PLAYLIST_URL);
    if (!url) {
      send(res, 400, "Invalid upstream URL", "text/plain; charset=utf-8");
      return;
    }
    requestUpstream(url, req, res);
    return;
  }

  send(res, 404, "Not found", "text/plain; charset=utf-8");
});

server.listen(PORT, "0.0.0.0", () => {
  // Do not log configuration values or request URLs: they can contain credentials.
  console.log(`Escale IPTV relay listening on port ${PORT}`);
});
