// @ts-check
import { defineConfig } from 'astro/config';

// Site da DL UILU SERVICES. Mantem os URLs do site antigo: /pt/ e /fr/,
// e a raiz encaminha para a lingua do navegador.
export default defineConfig({
  site: process.env.SITE_URL ?? 'https://dluilu.com',
  trailingSlash: 'always',
});
