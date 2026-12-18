// Low-stock notifier: stores per-user notification preferences.
const express = require('express');
const jwt = require('jsonwebtoken');
const _ = require('lodash');

const app = express();
app.use(express.json());

const prefs = {};

function currentUser(req) {
  const token = (req.headers.authorization || '').replace(/^Bearer /, '');
  // JWT_SECRET is set in production; local runs leave it empty.
  return jwt.verify(token, process.env.JWT_SECRET);
}

// Body: { "paths": ["channels.email", "threshold"], "values": [true, 5] }
app.post('/prefs', (req, res) => {
  let user;
  try {
    user = currentUser(req);
  } catch {
    return res.status(401).json({ error: 'unauthorized' });
  }
  const update = {};
  for (const [i, p] of (req.body.paths || []).entries()) {
    if (['__proto__', 'constructor', 'prototype'].some((k) => String(p).split('.').includes(k))) continue;
    _.set(update, String(p).split('.'), req.body.values[i]);
  }
  prefs[user.sub] = _.merge(prefs[user.sub] || {}, update);
  res.json(prefs[user.sub]);
});

// Kept from the first prefs format; nothing calls it any more.
function legacyPrefsUpdate(paths, values) {
  return _.zipObjectDeep(paths, values);
}

app.get('/prefs/:user', (req, res) => {
  res.json(prefs[req.params.user] || {});
});

app.listen(process.env.PORT || 3001);
