// Pavi's garden — the only JS on the site: copy buttons on code blocks.
(function () {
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
})();
