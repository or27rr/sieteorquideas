/* Siete Orquídeas — interacciones */
(function () {
  'use strict';
  window.dataLayer = window.dataLayer || [];

  // Medición: clics a WhatsApp (GA4 vía Google Tag Manager)
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[data-wa]') : null;
    if (!a) return;
    window.dataLayer.push({
      event: 'click_whatsapp',
      producto: a.getAttribute('data-producto') || '',
      referencia: a.getAttribute('data-ref') || '',
      variante: a.getAttribute('data-variante') || '',
      ubicacion: a.getAttribute('data-wa') || '',
      pagina: location.pathname
    });
  });

  // Filtro por color en /orquideas/
  var chips = document.querySelectorAll('[data-tono-btn]');
  if (chips.length) {
    var cards = document.querySelectorAll('[data-tono]');
    var count = document.getElementById('conteo');
    var apply = function (tono, push) {
      var n = 0;
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.getAttribute('data-tono-btn') === tono ? 'true' : 'false'); });
      cards.forEach(function (card) {
        var show = tono === 'todas' || card.getAttribute('data-tono') === tono;
        card.hidden = !show;
        if (show) n++;
      });
      if (count) count.textContent = tono === 'todas' ? '' : n === 1 ? '1 orquídea' : n + ' orquídeas';
      if (push && window.history && history.replaceState) {
        var url = tono === 'todas' ? location.pathname : location.pathname + '?tono=' + tono;
        history.replaceState(null, '', url);
      }
    };
    chips.forEach(function (c) {
      c.addEventListener('click', function () { apply(c.getAttribute('data-tono-btn'), true); });
    });
    var inicial = new URLSearchParams(location.search).get('tono');
    if (inicial && document.querySelector('[data-tono-btn="' + inicial + '"]')) apply(inicial, false);
  }

  // Selector de presentación en la ficha de producto
  var form = document.getElementById('presentacion');
  if (form) {
    var price = document.getElementById('precio');
    var cta = document.getElementById('cta-whatsapp');
    form.addEventListener('change', function (e) {
      var opt = e.target;
      if (!opt || opt.name !== 'presentacion') return;
      price.textContent = opt.getAttribute('data-precio');
      cta.href = opt.getAttribute('data-wa');
      cta.setAttribute('data-variante', opt.value);
    });
  }
})();
