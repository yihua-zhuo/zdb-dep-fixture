const test = require('node:test');
const assert = require('node:assert');
const _ = require('lodash');

test('a preferences update builds nested keys from dotted paths', () => {
  assert.deepStrictEqual(_.zipObjectDeep(['channels.email', 'threshold'], [true, 5]), { channels: { email: true }, threshold: 5 });
});

test('a later update merges into the stored preferences', () => {
  const stored = { channels: { email: true }, threshold: 5 };
  assert.deepStrictEqual(_.merge(stored, _.zipObjectDeep(['channels.sms'], [false])), { channels: { email: true, sms: false }, threshold: 5 });
});
