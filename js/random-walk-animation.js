// random-walk-animation.js
//
// Animate a simple random walk, one coin flip at a time, then start over with
// a fresh walk. Fills every element with class "walk-animation". Options are
// read from data attributes on that element:
//
//   data-steps     Number of flips in each walk (default 10).
//   data-interval  Milliseconds between flips (default 1000).
//   data-pause     Milliseconds to hold the finished walk (default 2500).
//
// Colors match the matplotlib figures (Colors in arcsine_laws/plots.py).

(function () {
  "use strict";

  var COLORS = {
    blue: "#2a78d6",
    ink: "#52514e",
  };

  var SVG_NS = "http://www.w3.org/2000/svg";

  // Drawing area, in viewBox units. The SVG scales to the page width.
  var WIDTH = 700;
  var HEIGHT = 130;
  var MARGIN = { top: 20, right: 20, bottom: 40, left: 20 };

  // Smallest vertical extent, so short walks don't fill the whole height.
  var MIN_Y_EXTENT = 5;

  function svgElement(name, attributes) {
    var element = document.createElementNS(SVG_NS, name);
    for (var key in attributes) {
      element.setAttribute(key, attributes[key]);
    }
    return element;
  }

  // Flips are +1 (heads) or -1 (tails); positions are partial sums from 0.
  function sampleWalk(nSteps) {
    var flips = [];
    var positions = [0];
    for (var i = 0; i < nSteps; i++) {
      var flip = Math.random() < 0.5 ? 1 : -1;
      flips.push(flip);
      positions.push(positions[i] + flip);
    }
    return { flips: flips, positions: positions };
  }

  function WalkAnimation(container) {
    this.container = container;
    this.nSteps = parseInt(container.dataset.steps || "10", 10);
    this.interval = parseInt(container.dataset.interval || "1000", 10);
    this.pause = parseInt(container.dataset.pause || "2500", 10);
    this.reducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    this.svg = svgElement("svg", {
      viewBox: "0 0 " + WIDTH + " " + HEIGHT,
      width: "100%",
      role: "img",
      "aria-label": "A random walk drawn one coin flip at a time: up for heads, down for tails.",
    });
    this.svg.style.display = "block";
    this.svg.style.maxWidth = WIDTH + "px";
    this.svg.style.margin = "0 auto";
    container.appendChild(this.svg);
  }

  WalkAnimation.prototype.x = function (t) {
    var plotWidth = WIDTH - MARGIN.left - MARGIN.right;
    return MARGIN.left + plotWidth * t / this.nSteps;
  };

  WalkAnimation.prototype.y = function (position) {
    var plotHeight = HEIGHT - MARGIN.top - MARGIN.bottom;
    var middle = MARGIN.top + plotHeight / 2;
    return middle - plotHeight * position / (2 * this.yExtent);
  };

  // Clear the SVG and draw the axes for a new walk.
  WalkAnimation.prototype.drawAxes = function () {
    while (this.svg.firstChild) {
      this.svg.removeChild(this.svg.firstChild);
    }

    // Dashed line at a tie score.
    this.svg.appendChild(svgElement("line", {
      x1: this.x(0), x2: this.x(this.nSteps),
      y1: this.y(0), y2: this.y(0),
      stroke: COLORS.ink, "stroke-dasharray": "4 3", "stroke-width": 1,
    }));

    this.path = svgElement("polyline", {
      points: this.x(0) + "," + this.y(0),
      fill: "none", stroke: COLORS.blue, "stroke-width": 2.5,
      "stroke-linejoin": "round", "stroke-linecap": "round",
    });
    this.svg.appendChild(this.path);

    this.head = svgElement("circle", {
      cx: this.x(0), cy: this.y(0), r: 5, fill: COLORS.blue,
    });
    this.svg.appendChild(this.head);
  };

  // Extend the drawing through flip number t, and label that flip.
  WalkAnimation.prototype.drawFlip = function (t) {
    var px = this.x(t);
    var py = this.y(this.walk.positions[t]);
    this.path.setAttribute(
      "points", this.path.getAttribute("points") + " " + px + "," + py
    );
    this.head.setAttribute("cx", px);
    this.head.setAttribute("cy", py);

    var label = svgElement("text", {
      x: px, y: HEIGHT - MARGIN.bottom + 20,
      "text-anchor": "middle", "font-size": 14, fill: COLORS.ink,
    });
    label.textContent = this.walk.flips[t - 1] === 1 ? "H" : "T";
    this.svg.appendChild(label);
  };

  WalkAnimation.prototype.newWalk = function () {
    this.walk = sampleWalk(this.nSteps);
    var largest = Math.max.apply(null, this.walk.positions.map(Math.abs));
    this.yExtent = Math.max(MIN_Y_EXTENT, largest);
    this.drawAxes();
  };

  WalkAnimation.prototype.start = function () {
    var self = this;
    self.newWalk();

    // Without motion, show one finished walk and stop.
    if (self.reducedMotion) {
      for (var t = 1; t <= self.nSteps; t++) {
        self.drawFlip(t);
      }
      return;
    }

    var t = 0;
    function tick() {
      t += 1;
      self.drawFlip(t);
      if (t < self.nSteps) {
        setTimeout(tick, self.interval);
      } else {
        setTimeout(function () {
          t = 0;
          self.newWalk();
          setTimeout(tick, self.interval);
        }, self.pause);
      }
    }
    setTimeout(tick, self.interval);
  };

  function init() {
    var containers = document.querySelectorAll(".walk-animation");
    for (var i = 0; i < containers.length; i++) {
      new WalkAnimation(containers[i]).start();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
