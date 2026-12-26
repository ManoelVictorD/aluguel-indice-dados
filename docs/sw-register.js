// Registro do service worker (ESP-07), sem telemetria.
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('sw.js').catch(() => { /* sem service worker o comparador de índices abre online do mesmo jeito */ });
  });
}
