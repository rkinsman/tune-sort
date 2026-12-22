import starlight from '@astrojs/starlight';
import { defineConfig } from 'astro/config';
import starlightLinksValidator from 'starlight-links-validator';

export default defineConfig({
  site: 'https://tune-sort.kinsman.app',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'TuneSort',
      logo: { src: './src/assets/icon.svg' },
      customCss: ['./src/styles/theme.css'],
      components: {
        Header: './src/components/Header.astro',
        Hero: './src/components/Hero.astro',
        Footer: './src/components/Footer.astro',
        MobileMenuFooter: './src/components/MobileMenuFooter.astro',
      },
      social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/rkinsman/tune-sort' }],
      plugins: [starlightLinksValidator()],
      sidebar: [
        { label: 'Start here', items: ['start/install', 'start/first-sort'] },
        { label: 'Guides', items: ['guides/mac-app', 'guides/review', 'guides/sources'] },
        { label: 'Reference', items: ['reference/commands', 'reference/tunings', 'reference/lookup'] },
        'contributing',
      ],
    }),
  ],
});
