#!/usr/bin/env node
/*
 * Matrix Quant dashboard launcher.
 *
 * Browsers block direct JavaScript calls to Alpaca's market-data host
 * (data.alpaca.markets) and to most AI provider APIs (CORS policy), which is
 * why the dashboard gets no prices, news, or AI when opened as a plain file.
 * This tiny server — no npm install needed, plain Node — serves the dashboard
 * and forwards those calls from the same origin, so everything works.
 *
 * Usage:
 *   node run-dashboard.js
 *   then open  http://localhost:8787
 *
 * Your API keys never leave your machine: they stay in your browser's
 * localStorage and are forwarded straight to Alpaca / the AI provider.
 */
'use strict';

const http = require('http');
const https = require('https');
const fs = require('fs');
const path = require('path');

const PORT = process.env.PORT || 8787;
const DASHBOARD = path.join(__dirname, 'matrix-quant-dashboard.html');

const ROUTES = {
  '/paper/':        'paper-api.alpaca.markets',
  '/data/':         'data.alpaca.markets',
  '/ai/deepseek/':  'api.deepseek.com',
  '/ai/openai/':    'api.openai.com',
  '/ai/anthropic/': 'api.anthropic.com',
};

// Headers that must not be forwarded upstream.
const STRIP = new Set(['host', 'origin', 'referer', 'connection', 'content-length', 'accept-encoding']);

const server = http.createServer((req, res) => {
  // Static: serve the dashboard itself.
  if (req.method === 'GET' && (req.url === '/' || req.url === '/matrix-quant-dashboard.html')) {
    fs.readFile(DASHBOARD, (err, buf) => {
      if (err) {
        res.writeHead(500, { 'Content-Type': 'text/plain' });
        res.end('Cannot read matrix-quant-dashboard.html — keep run-dashboard.js in the same folder.');
        return;
      }
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      res.end(buf);
    });
    return;
  }

  // Proxy: match a route prefix and forward everything else on the path.
  const prefix = Object.keys(ROUTES).find(p => req.url.startsWith(p));
  if (!prefix) {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not found');
    return;
  }

  const headers = {};
  for (const [k, v] of Object.entries(req.headers)) {
    if (!STRIP.has(k.toLowerCase())) headers[k] = v;
  }

  const upstream = https.request({
    hostname: ROUTES[prefix],
    path: '/' + req.url.slice(prefix.length),
    method: req.method,
    headers,
  }, (ures) => {
    const outHeaders = { ...ures.headers };
    delete outHeaders['content-length'];
    delete outHeaders['transfer-encoding'];
    res.writeHead(ures.statusCode, outHeaders);
    ures.pipe(res);
  });

  upstream.on('error', (e) => {
    res.writeHead(502, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'proxy error: ' + e.message }));
  });

  upstream.setTimeout(30000, () => upstream.destroy(new Error('upstream timeout')));
  req.pipe(upstream);
});

server.listen(PORT, '127.0.0.1', () => {
  console.log('');
  console.log('  💰 Matrix Quant dashboard running');
  console.log(`  →  open  http://localhost:${PORT}  in your browser`);
  console.log('');
  console.log('  (leave this window open while trading; Ctrl+C to stop)');
});
