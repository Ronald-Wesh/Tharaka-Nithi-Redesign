const normalize = value => String(value).normalize('NFKD').replace(/\p{M}/gu, '').toLocaleLowerCase('en');
const terms = query => normalize(query).match(/[\p{L}\p{N}]+/gu) || [];

export function searchCatalog(entries, query) {
  const words = terms(query);
  if (!words.length) return [];
  return entries.filter(entry => {
    const content = normalize([entry.title, entry.description, entry.category, ...(entry.tags || [])].join(' '));
    return words.every(word => content.includes(word));
  });
}

export async function loadCatalog(fetcher = fetch) {
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 8000);
  try {
    const response = await fetcher(new URL('./assets/catalog.json', import.meta.url), { signal: controller.signal });
    if (!response.ok) throw new Error('Request failed');
    const entries = await response.json();
    if (!Array.isArray(entries) || !entries.every(entry =>
      entry && ['id', 'title', 'description', 'category', 'href'].every(key => typeof entry[key] === 'string' && entry[key].length > 0)
      && /^#[a-z][a-z0-9-]*$/.test(entry.href)
      && Array.isArray(entry.tags) && entry.tags.every(tag => typeof tag === 'string')
    )) throw new Error('Invalid catalog');
    return entries;
  } catch {
    throw new Error('County information could not be loaded. Please try again.');
  } finally {
    clearTimeout(timeout);
  }
}
