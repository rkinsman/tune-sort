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
