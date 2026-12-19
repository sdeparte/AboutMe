// Moteur autonome minimal pour ouvrir les planches .dc.html hors du canevas Claude Design.
// Gère : {{valeur}}, {{a.b}}, <sc-for list="{{liste}}" as="x">, onClick="{{fonction}}", setState().
// Les images /_blob/<id> sont redirigées vers ../images/<id>.<ext> (table dans images.js).
(function () {
  const EXT = window.DC_IMAGES || {};
  const img = s => String(s).replace(/\/_blob\/([0-9a-f]{32})/g, (m, id) => (EXT[id] ? '../images/' + id + '.' + EXT[id] : m));
  window.DCLogic = class {
    constructor(p) { this.props = p || {}; this.state = {}; }
    setState(u) { Object.assign(this.state, typeof u === 'function' ? u(this.state) : u); render(); }
  };
  let comp, tpl, host, H = [];
  window.__h = (k, e) => H[k] && H[k](e);
  const get = (scope, path) => path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), scope);
  const fill = (s, scope) => s.replace(/\{\{\s*([\w.$]+)\s*\}\}/g, (m, p) => {
    const v = get(scope, p);
    if (v === undefined) return m;
    if (typeof v === 'function') { H.push(v); return '__h(' + (H.length - 1) + ',event)'; }
    return v;
  });
  const loops = (s, scope) => s.replace(/<sc-for\s+list="\{\{\s*([\w.$]+)\s*\}\}"\s+as="(\w+)"[^>]*>([\s\S]*?)<\/sc-for>/g,
    (m, l, as, inner) => (get(scope, l) || []).map(it => fill(inner, Object.assign({}, scope, { [as]: it }))).join(''));
  function render() { H = []; const v = comp.renderVals(); host.innerHTML = img(fill(loops(tpl, v), v)); }
  document.addEventListener('DOMContentLoaded', () => {
    host = document.querySelector('x-dc');
    tpl = host.innerHTML;
    const sc = document.querySelector('script[data-dc-script]');
    const props = JSON.parse(sc.getAttribute('data-props') || '{}');
    const C = new Function('DCLogic', sc.textContent + '\n;return Component;')(window.DCLogic);
    comp = new C(props);
    if (!comp.state) comp.state = {};
    render();
    if (comp.componentDidMount) comp.componentDidMount();
  });
})();
