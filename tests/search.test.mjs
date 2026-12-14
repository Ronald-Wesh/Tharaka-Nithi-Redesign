import test from 'node:test';
import assert from 'node:assert/strict';
import { searchCatalog, loadCatalog } from '../prototype/search.mjs';

const entries = [
  { id: 'tender', title: 'Road maintenance supplier briefing', category: 'Tender', description: 'A sample opportunity', tags: ['tenders', 'roads'], href: '#notice-road' },
  { id: 'report', title: 'Report a service issue', category: 'Service', description: 'Road, waste and other concerns', tags: ['rubbish', 'refuse'], href: '#report-information' },
  { id: 'guide', title: 'Resident service guide', category: 'Document', description: 'Information and requirements', tags: ['documents', 'PDF', 'café'], href: '#document-summary' },
];

test('search is case insensitive and includes tags', () => {
  assert.deepEqual(searchCatalog(entries, 'TENDERS').map(e => e.id), ['tender']);
  assert.deepEqual(searchCatalog(entries, 'rubbish').map(e => e.id), ['report']);
});
test('all terms must match, regardless of extra whitespace', () => {
  assert.deepEqual(searchCatalog(entries, ' road   supplier ').map(e => e.id), ['tender']);
  assert.deepEqual(searchCatalog(entries, 'road PDF'), []);
});
test('accents normalize without breaking meaningful words', () => {
  assert.deepEqual(searchCatalog(entries, 'cafe').map(e => e.id), ['guide']);
});
test('blank, punctuation-only and unmatched queries give no results', () => {
  for (const query of ['', '   ', '?!', 'nonexistentxyz']) assert.deepEqual(searchCatalog(entries, query), []);
});
test('search never mutates the source catalog', () => {
  const original = structuredClone(entries);
  searchCatalog(entries, 'service');
  assert.deepEqual(entries, original);
});
test('markup-like queries remain plain query text', () => {
  assert.deepEqual(searchCatalog(entries, '<img onerror=alert(1)>'), []);
});
test('catalog loads valid local content', async () => {
  assert.deepEqual(await loadCatalog(async () => ({ ok: true, json: async () => entries })), entries);
});
test('network and HTTP errors produce recoverable messages', async () => {
  for (const fetcher of [async () => { throw new Error('offline'); }, async () => ({ ok: false })]) {
    await assert.rejects(() => loadCatalog(fetcher), /could not be loaded.*try again/i);
  }
});
test('malformed data and unsafe destinations are rejected', async () => {
  for (const content of [null, {}, [{ title: 'Missing fields' }], [{ ...entries[0], href: 'javascript:alert(1)' }]]) {
    await assert.rejects(() => loadCatalog(async () => ({ ok: true, json: async () => content })), /could not be loaded.*try again/i);
  }
});
