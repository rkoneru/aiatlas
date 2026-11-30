/**
 * Desktop sidebar: keep the menu group of the current page open, so you can see where you are.
 * The runtime closes every group on load and again when the page filter is cleared; this reopens
 * the current page's group afterwards. Phones (html.m-nav) use the Explore sheet instead.
 */
export function navCurrentGroup() {
  if (document.documentElement.classList.contains('m-nav')) return;
  const open = () => {
    const d = document.querySelector('#nav a.active')?.closest('details');
    if (d && !d.open) d.open = true;
  };
  open();
  document.getElementById('navx')?.addEventListener('click', () => setTimeout(open));
  const q = document.getElementById('navq') as HTMLInputElement | null;
  q?.addEventListener('input', () => { if (!q.value) setTimeout(open); });
}
