/* LearnGED · Correo del profesor en los exámenes de práctica.
   José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0

   1. El código de clase viene ya con 9999 (estudia por su cuenta).
   2. Si el estudiante lo cambia, aparece el campo «Correo de tu profesor» (opcional), que se valida al empezar.
   3. Con un correo válido, la copia automática del informe va a ese profesor, con copia (Cc) a LearnGED.
   4. Si lo deja en blanco, la copia va, como siempre, al correo de LearnGED (CORREO_DOCENTE del examen).
   Con 9999 nada cambia: el resultado no se envía salvo que el estudiante pulse «Enviar mi resultado a un profesor».
   Los builders de tools/ (examen_port.escribir) cargan este archivo y cambian la llamada de la copia al docente por
   correoDestinoDocente(CORREO_DOCENTE). */
(function () {
  "use strict";
  var EN = (document.documentElement.lang || "").slice(0, 2) === "en";
  var CLAVE = "learnged_correo_profesor:" + location.pathname;
  function T(en, es) { return EN ? en : es; }
  function valido(v) { return /^[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}$/.test(String(v || "").trim()); }
  function leer() { try { return localStorage.getItem(CLAVE) || ""; } catch (e) { return ""; } }
  function guardar(v) { try { if (v) localStorage.setItem(CLAVE, v); else localStorage.removeItem(CLAVE); } catch (e) {} }

  var grupo, bloque, campo, error;
  function esAutodidacta() { return !grupo || String(grupo.value || "").trim() === "9999"; }

  /* Lo usa el examen al mandar la copia automática al docente. */
  window.correoDestinoDocente = function (porDefecto) {
    var c = campo ? campo.value.trim() : leer();
    if (!esAutodidacta() && valido(c)) return c;
    return porDefecto;
  };

  /* La copia (Cc) de ese envío: si el informe va a un profesor, LearnGED recibe copia (va en el mismo envío,
     no gasta otro) para que el procesador de grupo siga viendo todos los informes. */
  window.copiaDocente = function (correoLearnGED, ccPorDefecto) {
    var destino = window.correoDestinoDocente(correoLearnGED);
    if (destino !== correoLearnGED) return correoLearnGED;
    return ccPorDefecto;
  };

  function actualizar() {
    if (!bloque) return;
    var ver = !esAutodidacta();
    bloque.hidden = !ver;
    if (!ver) { error.textContent = ""; campo.removeAttribute("aria-invalid"); }
  }

  function comprobar() {
    var v = campo.value.trim();
    if (bloque.hidden || v === "" || valido(v)) {
      error.textContent = ""; campo.removeAttribute("aria-invalid");
      guardar(bloque.hidden ? "" : v);
      return true;
    }
    error.textContent = T("Check your teacher’s email, for example name@school.edu. Or leave it blank.",
                          "Revisa el correo de tu profesor, por ejemplo nombre@escuela.edu. O déjalo en blanco.");
    campo.setAttribute("aria-invalid", "true");
    campo.focus();
    return false;
  }

  function montar() {
    grupo = document.getElementById("campoGrupoInicio");
    if (!grupo || document.getElementById("campoCorreoProfesor")) return;
    if (!String(grupo.value || "").trim()) grupo.value = "9999";

    bloque = document.createElement("div");
    bloque.className = "campo-correo-profesor";
    bloque.style.cssText = "margin:16px 0 4px";
    bloque.innerHTML =
      '<label for="campoCorreoProfesor" style="display:block;font-weight:700;margin-bottom:6px">' +
        T("Your teacher’s email (optional)", "Correo de tu profesor (opcional)") + "</label>" +
      '<input type="email" id="campoCorreoProfesor" autocomplete="off" inputmode="email" spellcheck="false" ' +
        'aria-describedby="ayudaCorreoProfesor errorCorreoProfesor" placeholder="' + T("teacher@school.edu", "profesor@escuela.edu") + '" ' +
        'style="font:inherit;width:100%;max-width:420px;padding:10px 12px;border:2px solid #9aa5b1;border-radius:8px;box-sizing:border-box">' +
      '<p id="ayudaCorreoProfesor" style="margin:6px 0 0;font-size:.9em;color:#4d5866">' +
        T("If you write it, your report goes to your teacher when you finish, with a copy to LearnGED. If you leave it blank, it goes only to LearnGED.",
          "Si lo escribes, tu informe le llega a tu profesor al terminar, con copia a LearnGED. Si lo dejas en blanco, llega solo a LearnGED.") + "</p>" +
      '<p id="errorCorreoProfesor" role="alert" style="margin:6px 0 0;font-weight:700;color:#a4161a"></p>';
    campo = bloque.querySelector("input");
    error = bloque.querySelector("#errorCorreoProfesor");
    campo.value = leer();

    /* Va después de la ayuda del código de clase (o del propio campo si no la hay). */
    var ancla = grupo;
    var ids = (grupo.getAttribute("aria-describedby") || "").split(/\s+/);
    ids.forEach(function (id) {
      var e = id && document.getElementById(id);
      if (e && e.parentNode === grupo.parentNode && (ancla.compareDocumentPosition(e) & Node.DOCUMENT_POSITION_FOLLOWING)) ancla = e;
    });
    ancla.parentNode.insertBefore(bloque, ancla.nextSibling);

    grupo.addEventListener("input", actualizar);
    grupo.addEventListener("change", actualizar);
    campo.addEventListener("input", function () { if (error.textContent) comprobar(); });
    campo.addEventListener("blur", function () { if (campo.value.trim()) comprobar(); });
    actualizar();

    /* La pantalla inicial: el primer contenedor que, además del código, tiene un botón después de él (el de empezar).
       En Ciencias ese botón está fuera del recuadro del nombre. */
    function pantallaInicio() {
      var e = grupo.parentElement;
      while (e && e !== document.body) {
        var bs = e.querySelectorAll("button");
        for (var i = 0; i < bs.length; i++) {
          if (!bloque.contains(bs[i]) && (grupo.compareDocumentPosition(bs[i]) & Node.DOCUMENT_POSITION_FOLLOWING)) return e;
        }
        e = e.parentElement;
      }
      return document.body;
    }

    /* Antes de que arranque el examen: un correo mal escrito detiene el inicio y se explica. */
    function frena(e) {
      if (!bloque || bloque.hidden || !grupo.offsetParent) return;
      var t = e.target;
      if (bloque.contains(t)) { if (e.type === "keydown" && e.key === "Enter" && !comprobar()) { e.preventDefault(); e.stopImmediatePropagation(); } return; }
      var pantalla = pantallaInicio();
      var esBoton = t.closest && t.closest("button, [role=button], input[type=submit]");
      var esEnter = e.type === "keydown" && e.key === "Enter" && pantalla.contains(t);
      if ((e.type === "click" && esBoton && pantalla.contains(esBoton)) || esEnter) {
        if (!comprobar()) { e.preventDefault(); e.stopImmediatePropagation(); }
      }
    }
    document.addEventListener("click", frena, true);
    document.addEventListener("keydown", frena, true);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", montar); else montar();
})();
