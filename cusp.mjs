const byId = id => document.getElementById(id);
const vertical = "M270 432V0";
const horizontal = "M0 216H540";
const charts = [
  {
    axes: ["x","y"], title: "The boundary is singular",
    proof: "The plane is regular. At the origin, the equation of the cusp has no linear term and its tangent cone is a double line. Blow up the circled point.",
    map: "x = t²,  y = t³", factor: "y² − x³",
    trace: "(t², t³)", point: t => [t*t, t*t*t],
    strict: ["M477.36 464.832C339.12 216 270 216 270 216C270 216 339.12 216 477.36 -32.832", "Cusp · y² = x³"]
  },
  {
    axes: ["x","u"], title: "A smooth curve tangent to E₁",
    proof: "The cusp becomes the parabola x = u². Its tangent at the origin is x = 0, the exceptional curve itself. The two components have dependent linear terms. Blow up their point of tangency.",
    map: "y = xu", factor: "x²(u² − x)",
    trace: "(t², t)", point: t => [t*t, t],
    strict: ["M594 432Q-54 216 594 0", "Strict transform · x = u²"],
    e1: [vertical, "E₁ · x = 0"]
  },
  {
    axes: ["u","v"], title: "Two parameters, three lines",
    proof: "Each pair now meets transversely. All three lines pass through the same point, but a regular local ring of dimension two has only two parameters in a regular system. Blow up that triple point.",
    map: "x = uv,  y = u²v", factor: "u³v²(u − v)",
    trace: "(t, t)", point: t => [t,t],
    strict: ["M54 432L486 0", "Strict transform · u = v"],
    e1: [horizontal,"E₁ · v = 0"], e2: [vertical,"E₂ · u = 0"]
  },
  {
    axes: ["u","z"], title: "The three directions separate",
    proof: "On E₃ the strict transform meets z = 1 and E₁ meets z = 0. Both intersections are transverse. Switch to the v-chart to see E₂ at the third point of the exceptional projective line.",
    map: "v = uz,  x = u²z,  y = u³z", factor: "u⁶z²(1 − z)",
    trace: "(t, 1)", point: t => [t,1],
    strict: ["M0 72H540","Strict transform · z = 1"],
    e1: [horizontal,"E₁ · z = 0"], e3: [vertical,"E₃ · u = 0"]
  },
  {
    axes: ["v","w"], title: "The other chart of the same blowup",
    proof: "Here E₂ meets E₃ at w = 0. The strict transform meets E₃ at w = 1, the same point as z = 1 in the u-chart because zw = 1 on the overlap. E₁ is outside this chart.",
    map: "u = vw,  x = v²w,  y = v³w²", factor: "v⁶w³(w − 1)",
    trace: "(t, 1)", point: t => [t,1],
    strict: ["M0 72H540","Strict transform · w = 1"],
    e2: [horizontal,"E₂ · w = 0"], e3: [vertical,"E₃ · v = 0"]
  }
];
let stage = 0, other = false;
const current = () => charts[stage + Number(other)];
const components = ["strict","e1","e2","e3"];
const format = n => Number(n.toFixed(5)).toString().replace("-", "−");
function track() {
  const c = current();
  const t = Number(byId("parameter").value) / 100;
  const [x,y] = c.point(t);
  byId("point").setAttribute("transform", "translate(" + (270 + x * 144) + " " + (216 - y * 144) + ")");
  byId("point").style.display = byId("toggle-strict").checked ? "" : "none";
  byId("value").textContent = format(t);
  byId("parameter").setAttribute("aria-valuetext",format(t));
  byId("track").textContent = "(" + c.axes.join(", ") + ") = " + c.trace + " = (" + format(x) + ", " + format(y) + ")";
}
function draw() {
  const c = current();
  const fields = {
    horizontal: c.axes[0], vertical: c.axes[1], caption: c.title,
    description: c.proof, explain: c.proof, mapping: c.map, factor: c.factor,
    "mapping-label": stage ? "Chart map" : "Parametrization",
    advance: stage === 3 ? "Back to the cusp" : "Blow up the origin →"
  };
  for (const [id,text] of Object.entries(fields)) byId(id).textContent = text;
  byId("patches").hidden = stage !== 3;
  byId("u-chart").setAttribute("aria-pressed", String(!other));
  byId("v-chart").setAttribute("aria-pressed", String(other));
  byId("back").disabled = stage === 0;
  byId("centre").style.display = stage === 3 ? "none" : "";
  for (const btn of document.querySelectorAll("[data-stage]"))
    btn.setAttribute("aria-pressed", String(Number(btn.dataset.stage) === stage));
  for (const id of components) {
    const item = c[id], box = byId("toggle-" + id);
    box.parentElement.hidden = !item;
    byId(id).setAttribute("d",item ? item[0] : "");
    byId(id).style.display = item && box.checked ? "" : "none";
    byId(id + "-name").textContent = item ? item[1] : "";
  }
  track();
}
function select(next, second = false) {
  stage = next;
  other = second;
  draw();
}
for (const btn of document.querySelectorAll("[data-stage]"))
  btn.addEventListener("click", () => select(Number(btn.dataset.stage)));
for (const id of components) byId("toggle-" + id).addEventListener("change", draw);
byId("parameter").addEventListener("input", track);
byId("zero").addEventListener("click", () => { byId("parameter").value = 0; track(); });
byId("back").addEventListener("click", () => select(Math.max(0, stage-1)));
byId("advance").addEventListener("click", () => select((stage+1)%4));
byId("u-chart").addEventListener("click", () => select(3));
byId("v-chart").addEventListener("click", () => select(3, true));
draw();
