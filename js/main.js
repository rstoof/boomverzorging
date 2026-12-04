// Mobile navigation toggle
document.addEventListener('DOMContentLoaded', function () {
    var toggle = document.getElementById('nav-toggle');
    var menu = document.getElementById('nav-menu');
    if (!toggle || !menu) return;
    toggle.addEventListener('click', function () {
        var open = menu.classList.toggle('active');
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function (e) {
        if (!toggle.contains(e.target) && !menu.contains(e.target)) {
            menu.classList.remove('active');
            toggle.setAttribute('aria-expanded', 'false');
        }
    });
});

// Count clicks on call / WhatsApp / mail links (only if GoatCounter is loaded)
document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || !window.goatcounter || !window.goatcounter.count) return;
    var h = a.getAttribute('href');
    var kind = h.indexOf('tel:') === 0 ? 'klik-bel' : h.indexOf('wa.me') > -1 ? 'klik-whatsapp' : h.indexOf('mailto:') === 0 ? 'klik-mail' : null;
    if (kind) window.goatcounter.count({ path: kind + ' ' + location.pathname, title: kind, event: true });
});
