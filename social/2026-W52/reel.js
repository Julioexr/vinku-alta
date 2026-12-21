// Motor de animación de los reels de Vinku. Cada elemento con data-in aparece en ese segundo
// (data-anim: up | fade | pop | left) y desaparece en data-out si lo tiene.
// Al abrir la plantilla en el navegador se reproduce sola; render_reel.py la graba con #capture.
(function () {
  const ease = (x) => 1 - Math.pow(1 - x, 3);
  const clamp = (x) => Math.max(0, Math.min(1, x));
  window.reelDuration = parseFloat(document.body.dataset.duration || "15");
  window.reelRender = function (t) {
    document.querySelectorAll("[data-in]").forEach((el) => {
      const tin = parseFloat(el.dataset.in);
      const tout = el.dataset.out ? parseFloat(el.dataset.out) : Infinity;
      const p = ease(clamp((t - tin) / 0.45));
      const q = clamp((t - tout) / 0.35);
      const a = el.dataset.anim || "fade";
      el.style.opacity = String(p * (1 - q));
      el.style.visibility = p * (1 - q) <= 0.001 ? "hidden" : "visible";
      el.style.transform =
        a === "up" ? `translateY(${(1 - p) * 60}px)` :
        a === "pop" ? `translateY(${(1 - p) * 20}px) scale(${0.92 + 0.08 * p})` :
        a === "left" ? `translateX(${-(1 - p) * 60}px)` : "";
    });
    // Extra de este reel: data-wag="grados" balancea el elemento (el perro que no se está quieto).
    document.querySelectorAll("[data-wag]").forEach((el) => {
      const hz = parseFloat(el.dataset.hz || "1.6");
      el.style.transform = `rotate(${Math.sin(t * hz * 2 * Math.PI) * parseFloat(el.dataset.wag)}deg)`;
    });
  };
  window.reelRender(0);
  if (location.hash !== "#capture") {
    const start = performance.now();
    const loop = (now) => {
      const t = ((now - start) / 1000) % (window.reelDuration + 1);
      window.reelRender(t);
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }
})();
