document.addEventListener('DOMContentLoaded', function() {
  document.querySelectorAll('.short-text').forEach(function(el) {
    el.style.cursor = 'pointer';
    el.title = 'Нажмите, чтобы развернуть';
    const full = el.getAttribute('data-full');
    const short = el.textContent;
    el.addEventListener('click', function() {
      if (el.textContent === full) {
        el.textContent = short;
      } else {
        el.textContent = full;
      }
    });
  });
});
