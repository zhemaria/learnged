/* LearnGED · Rumbo al college · ayudas comunes para las prácticas de las lecciones (después de /math/practice.js) */
function neg(n){ return n < 0 ? "−" + Math.abs(n) : String(n); }
function mcdC(a, b){ a = Math.abs(a); b = Math.abs(b); return b ? mcdC(b, a % b) : a; }
function frC(n, d){ if (d < 0){ n = -n; d = -d; } var g = mcdC(n, d) || 1; n /= g; d /= g; return d === 1 ? neg(n) : neg(n) + "/" + d; }
function supC(v){ var m = {0:"⁰",1:"¹",2:"²",3:"³",4:"⁴",5:"⁵",6:"⁶",7:"⁷",8:"⁸",9:"⁹","-":"⁻",x:"ˣ"}; return String(v).split("").map(function(k){ return m[k] || k; }).join(""); }
function sgC(n){ return n < 0 ? " − " + Math.abs(n) : " + " + n; }
/* opciones únicas a partir de una lista [correcta, distractores…]: [{clave, html}] con la correcta = "ok" */
function opcC(lista){ var vis = {}, out = []; lista.forEach(function(x, i){ if (out.length < 4 && !vis[x]){ vis[x] = 1; out.push({clave: i === 0 ? "ok" : "d" + i, html: x}); } }); return out; }
function poliC(cs){ /* cs: coeficientes de mayor a menor grado → "2x² − 3x + 1" */
  var g = cs.length - 1, s = "";
  cs.forEach(function(c, i){ var e = g - i; if (!c) return; var a = Math.abs(c), v = e === 0 ? "" : e === 1 ? "x" : "x" + supC(e);
    var co = (a === 1 && e > 0) ? "" : String(a); s += (s ? (c < 0 ? " − " : " + ") : (c < 0 ? "−" : "")) + co + v; });
  return s || "0";
}
var PI_TXT = ["0", "π/6", "π/4", "π/3", "π/2", "2π/3", "3π/4", "5π/6", "π", "7π/6", "5π/4", "4π/3", "3π/2", "5π/3", "7π/4", "11π/6"];
var PI_DEG = [0, 30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330];
