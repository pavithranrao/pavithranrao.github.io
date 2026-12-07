// Pavi's garden — copy buttons + theme toggle (auto → light → dark).
(function () {
  // ---------- theme ----------
  var media = window.matchMedia('(prefers-color-scheme: dark)');

  function stored() {
    try { return localStorage.getItem('theme') || 'auto'; }
    catch (e) { return 'auto'; }
  }

  function setStored(value) {
    try {
      if (value === 'auto') localStorage.removeItem('theme');
      else localStorage.setItem('theme', value);
    } catch (e) { /* private mode etc. — ignore */ }
  }

  function effective() {
    var s = stored();
    return s === 'auto' ? (media.matches ? 'dark' : 'light') : s;
  }

  function apply() {
    document.documentElement.setAttribute('data-theme', effective());
    var btn = document.getElementById('theme-toggle');
    if (btn) {
      btn.dataset.mode = stored();
      btn.title = 'Theme: ' + stored() + (stored() === 'auto' ? ' (follows system)' : '');
    }
  }

  media.addEventListener('change', apply); // keep following the system while in auto

  // ---------- copy buttons ----------
  document.querySelectorAll('.prose .codehilite').forEach(function (block) {
    var pre = block.querySelector('pre');
    if (!pre) return;

    var btn = document.createElement('button');
    btn.className = 'copy-btn';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Copy code');
    btn.textContent = 'copy';

    btn.addEventListener('click', function () {
      navigator.clipboard.writeText(pre.innerText).then(function () {
        btn.textContent = 'copied ✓';
        setTimeout(function () { btn.textContent = 'copy'; }, 1500);
      });
    });

    block.appendChild(btn);
  });

  // ---------- toggle wiring ----------
  var toggle = document.getElementById('theme-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var order = ['auto', 'light', 'dark'];
      setStored(order[(order.indexOf(stored()) + 1) % order.length]);
      apply();
    });
  }

  apply();
})();
