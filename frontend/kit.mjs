// The stylesheet, font and licences of Kumo.
import { FACES, FONTS, NOTICES, stylesheet } from './kumo.mjs';

export { FACES, FONTS, NOTICES };

export async function sheets(read) {
  const { version } = JSON.parse(read('@cloudflare/kumo/package.json'));
  const css = { source: await stylesheet(), dark: ['.kumo-dark'], light: [] };
  return [{ name: 'cloudflare-kumo', title: `Kumo ${version}`, css }];
}
