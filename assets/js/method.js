/* /method — mark the stage nearest the viewport centre.
   Progressive only: without it, the page is complete and correct. */
(function () {
  "use strict";

  if (!("IntersectionObserver" in window) || !history.replaceState) return;

  var stages = Array.prototype.slice.call(document.querySelectorAll("#stages li[id^='stage-']"));
  var nodes = Array.prototype.slice.call(document.querySelectorAll(".ribbon a[data-stage]"));
  if (!stages.length || !nodes.length) return;

  var visible = new Map();
  var current = null;

  function select(id) {
    if (id === current) return;
    current = id;
    nodes.forEach(function (node) {
      if (node.getAttribute("data-stage") === id) {
        node.setAttribute("aria-current", "true");
      } else {
        node.removeAttribute("aria-current");
      }
    });
    history.replaceState(null, "", "#" + id);
  }

  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) visible.set(entry.target.id, entry);
        else visible.delete(entry.target.id);
      });

      var best = null;
      var bestDistance = Infinity;
      var centre = window.innerHeight / 2;
      visible.forEach(function (entry) {
        var box = entry.boundingClientRect;
        var distance = Math.abs(box.top + box.height / 2 - centre);
        if (distance < bestDistance) {
          bestDistance = distance;
          best = entry.target.id;
        }
      });

      if (best) select(best);
    },
    { rootMargin: "-40% 0px -40% 0px", threshold: 0 }
  );

  stages.forEach(function (stage) {
    observer.observe(stage);
  });
})();
