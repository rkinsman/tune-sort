export interface NavLink {
  label: string;
  href: string;
  external?: boolean;
}

/** The top-bar links, shared by the header, the mobile menu and the landing footer. */
export const navLinks: NavLink[] = [
  { label: 'Features', href: '/#features' },
  { label: 'Mac app', href: '/guides/mac-app/' },
  { label: 'Docs', href: '/start/install/' },
  { label: 'GitHub', href: 'https://github.com/rkinsman/tune-sort', external: true },
];

/**
 * The top-bar link that `path` falls under: the Mac app guide is "Mac app",
 * and every other docs page is "Docs". The landing page has none.
 */
export function currentNavLabel(path: string): string | undefined {
  if (path === '/' || path === '/404/' || path === '/404') return undefined;
  if (path.startsWith('/guides/mac-app/')) return 'Mac app';
  return 'Docs';
}
