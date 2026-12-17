"use strict";
/* Aluguel Índice Dados — simulação local, sem coleta.
   Dezembro/2026 é oficial com fonte e data; mês sem fonte nasce vazio
   e editável, e valor digitado nunca é rotulado como oficial. */
try { if (window.top !== window.self) { window.top.location = window.self.location; } } catch (e) { /* frame de outra origem: CSP/headers cuidam */ }

var INDICES = [
  { nome: "IGP-M", campo: "pct-igpm", fonte: "fonte-igpm", cor: "#c8552e" },
  { nome: "IPCA", campo: "pct-ipca", fonte: "fonte-ipca", cor: "#b9821e" },
  { nome: "IVAR", campo: "pct-ivar", fonte: "fonte-ivar", cor: "#14666b" }
];
var MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
  "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"];
var DADOS = window.DADOS || { series: [], fontes: [], a_verificar: [] };

function el(id) { return document.getElementById(id); }
function texto(tag, conteudo, classe) {
  var n = document.createElement(tag);
  if (classe) { n.className = classe; }
  n.textContent = conteudo;
  return n;
}
function brl(v) {
  return "R$ " + v.toLocaleString("pt-BR",
    { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}
function pct(v) {
  return v.toLocaleString("pt-BR",
    { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + "%";
}
function numero(id) {
  var v = parseFloat(el(id).value.replace(",", "."));
  return isFinite(v) ? v : null;
}
function linhaSerie(mes, indice) {
  for (var i = 0; i < DADOS.series.length; i++) {
    if (DADOS.series[i].mes_aniversario === mes &&
        DADOS.series[i].indice === indice) { return DADOS.series[i]; }
  }
  return null;
}
function fontePorId(id) {
  for (var i = 0; i < DADOS.fontes.length; i++) {
    if (DADOS.fontes[i].fonte_id === id) { return DADOS.fontes[i]; }
  }
  return null;
}
function dataBr(iso) {
  var p = iso.split("-");
  return p.length === 3 ? p[2] + "/" + p[1] + "/" + p[0] : iso;
}

function preencherMeses() {
  var sel = el("mes");
  for (var m = 1; m <= 12; m++) {
    var valor = "2026-" + (m < 10 ? "0" : "") + m;
    var op = document.createElement("option");
    op.value = valor;
    op.textContent = MESES[m - 1] + "/2026" +
      (m === 12 ? " (oficial registrado)" : " (sem fonte registrada)");
    sel.appendChild(op);
  }
  sel.value = "2026-12";
}

function carregarMes() {
  var mes = el("mes").value;
  var oficial = mes === "2026-12";
  INDICES.forEach(function (ix) {
    var linha = linhaSerie(mes, ix.nome);
    var campo = el(ix.campo);
    var rotulo = el(ix.fonte);
    if (linha && linha.natureza === "oficial") {
      campo.value = linha.acumulado_12m_pct;
      var f = fontePorId(linha.fonte_id);
      rotulo.textContent = "Oficial: " + (f ? f.editor : "") + ", " +
        dataBr(linha.data_fonte) + ". Editável para simular outro valor.";
    } else {
      campo.value = "";
      rotulo.textContent = "Sem fonte oficial registrada neste dataset. " +
        "Digite o acumulado oficial do mês para simular.";
    }
  });
  el("natureza-mes").textContent = oficial
    ? "Dezembro/2026: acumulados oficiais registrados, com fonte e data " +
      "em cada índice. Se você editar um valor, ele passa a ser simulação sua."
    : "Este mês não tem acumulado com fonte registrada aqui: os campos " +
      "nascem vazios de propósito. Valor digitado é simulação sua, nunca oficial.";
  simular();
}

function simular() {
  var aluguel = numero("aluguel");
  var caixa = el("resultado");
  caixa.textContent = "";
  if (aluguel === null || aluguel < 0 || aluguel > 10000000) {
    caixa.appendChild(texto("p", "Informe um aluguel mensal válido."));
    desenharGrafico([]);
    return null;
  }
  var resultados = INDICES.map(function (ix) {
    var p = numero(ix.campo);
    if (p === null || p < -50 || p > 200) {
      return { nome: ix.nome, cor: ix.cor, pct: null };
    }
    var aumento = Math.round(aluguel * p) / 100;
    return { nome: ix.nome, cor: ix.cor, pct: p, aumento: aumento,
             novo: Math.round((aluguel + aumento) * 100) / 100 };
  });
  var presentes = resultados.filter(function (r) { return r.pct !== null; });
  var grade = texto("div", "", "cartoes-resultado");
  resultados.forEach(function (r) {
    var cartao = texto("div", "", "resultado-indice");
    cartao.appendChild(texto("span", r.nome +
      (r.pct === null ? "" : " · " + pct(r.pct) + " em 12 meses")));
    if (r.pct === null) {
      cartao.appendChild(texto("b", "sem valor"));
      cartao.appendChild(texto("span",
        "Digite o acumulado oficial deste mês para simular."));
    } else {
      var ehMenor = presentes.every(function (o) { return r.novo <= o.novo; });
      var ehMaior = presentes.every(function (o) { return r.novo >= o.novo; });
      if (ehMenor && presentes.length > 1) { cartao.classList.add("menor"); }
      if (ehMaior && presentes.length > 1) { cartao.classList.add("maior"); }
      cartao.appendChild(texto("b", brl(r.novo)));
      cartao.appendChild(texto("span", "+" + brl(r.aumento) + "/mês · +" +
        brl(r.aumento * 12) + " em 12 meses"));
    }
    grade.appendChild(cartao);
  });
  caixa.appendChild(grade);
  if (presentes.length > 1) {
    var dif = texto("div", "", "diferencas");
    dif.appendChild(texto("strong", "Diferenças no mesmo contrato"));
    var lista = document.createElement("ul");
    for (var i = 0; i < presentes.length; i++) {
      for (var j = i + 1; j < presentes.length; j++) {
        var a = presentes[i], b = presentes[j];
        var d = Math.round((a.novo - b.novo) * 100) / 100;
        lista.appendChild(texto("li", a.nome + " − " + b.nome + ": " +
          brl(d) + "/mês (" + brl(d * 12) + " em 12 meses)."));
      }
    }
    dif.appendChild(lista);
    caixa.appendChild(dif);
  }
  desenharGrafico(presentes);
  return { aluguel: aluguel, mes: el("mes").value, resultados: resultados };
}

function svgEl(tag, attrs) {
  var n = document.createElementNS("http://www.w3.org/2000/svg", tag);
  Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
  return n;
}
function desenharGrafico(presentes) {
  var caixa = el("grafico");
  caixa.textContent = "";
  if (!presentes.length) { return; }
  var maximo = Math.max.apply(null, presentes.map(function (r) { return r.novo; }));
  var svg = svgEl("svg", { viewBox: "0 0 720 300", role: "presentation" });
  presentes.forEach(function (r, i) {
    var altura = maximo > 0 ? (r.novo / maximo) * 210 : 0;
    var x = 90 + i * 210;
    svg.appendChild(svgEl("rect", { x: x, y: 250 - altura, width: 130,
      height: altura, fill: r.cor }));
    var rotulo = svgEl("text", { x: x + 65, y: 275, "text-anchor": "middle",
      "font-size": "17", fill: "#22301f" });
    rotulo.textContent = r.nome;
    svg.appendChild(rotulo);
    var valor = svgEl("text", { x: x + 65, y: 240 - altura,
      "text-anchor": "middle", "font-size": "16", "font-weight": "bold",
      fill: "#22301f" });
    valor.textContent = brl(r.novo);
    svg.appendChild(valor);
  });
  caixa.appendChild(svg);
}

function celulaSegura(v) {
  var s = v === null || v === undefined ? "" : String(v);
  return /^[=+\-@\t\r]/.test(s) ? "'" + s : s;
}
function baixar(nome, conteudo, tipo) {
  var blob = new Blob([conteudo], { type: tipo });
  var url = URL.createObjectURL(blob);
  var a = document.createElement("a");
  a.href = url; a.download = nome;
  document.body.appendChild(a); a.click(); a.remove();
  URL.revokeObjectURL(url);
}
function exportar(formato) {
  var r = simular();
  if (!r) { return; }
  if (formato === "csv") {
    var linhas = ["mes_aniversario,indice,acumulado_12m_pct,aluguel_atual," +
      "aumento_mensal,novo_aluguel,custo_12_meses"];
    r.resultados.forEach(function (x) {
      linhas.push([celulaSegura(r.mes), x.nome,
        x.pct === null ? "sem fonte registrada" : x.pct, r.aluguel,
        x.pct === null ? "" : x.aumento.toFixed(2),
        x.pct === null ? "" : x.novo.toFixed(2),
        x.pct === null ? "" : (x.novo * 12).toFixed(2)].join(","));
    });
    baixar("aluguel-indice-dados.csv", linhas.join("\n") + "\n", "text/csv");
  } else if (formato === "json") {
    baixar("aluguel-indice-dados.json",
      JSON.stringify(r, null, 2) + "\n", "application/json");
  } else {
    var partes = ["Reajuste de aluguel — aniversário " + r.mes,
      "Aluguel atual: " + brl(r.aluguel)];
    r.resultados.forEach(function (x) {
      partes.push(x.pct === null
        ? x.nome + ": sem acumulado com fonte registrada para este mês."
        : x.nome + " (" + pct(x.pct) + " em 12 meses): novo aluguel " +
          brl(x.novo) + " (+" + brl(x.aumento) + "/mês).");
    });
    partes.push("Confira índice, mês de aniversário e defasagem na " +
      "cláusula do contrato antes de decidir.");
    baixar("aluguel-indice-dados.txt", partes.join("\n") + "\n", "text/plain");
  }
}

function tabelaSerie() {
  var corpo = el("tabela-serie").querySelector("tbody");
  for (var m = 1; m <= 12; m++) {
    var mes = "2026-" + (m < 10 ? "0" : "") + m;
    var tr = document.createElement("tr");
    if (m === 12) { tr.className = "oficial"; }
    tr.appendChild(texto("td", MESES[m - 1] + "/2026"));
    INDICES.forEach(function (ix) {
      var linha = linhaSerie(mes, ix.nome);
      tr.appendChild(texto("td", linha && linha.acumulado_12m_pct
        ? pct(parseFloat(linha.acumulado_12m_pct)) : "— a verificar"));
    });
    tr.appendChild(texto("td", m === 12
      ? "oficial, com fonte e data" : "vazio e editável, sem fonte registrada"));
    corpo.appendChild(tr);
  }
}

function projecaoCesta(variacao) {
  var meses = [];
  for (var m = 1; m <= 12; m++) {
    var peso = ((12 - m) * 3.85 + m * 4.64) / 12;
    meses.push({ mes: MESES[m - 1] + "/2027", m: m, peso: peso,
      extra: (peso - 3.85) / 100 * variacao });
  }
  return meses;
}
function desenharCesta() {
  var variacao = numero("variacao-cesta");
  if (variacao === null || variacao < -50 || variacao > 200) { variacao = 4.68; }
  var meses = projecaoCesta(variacao);
  var corpo = el("tabela-cesta").querySelector("tbody");
  corpo.textContent = "";
  meses.forEach(function (x) {
    var tr = document.createElement("tr");
    tr.appendChild(texto("td", x.mes));
    tr.appendChild(texto("td", x.m + " de 12"));
    tr.appendChild(texto("td", pct(x.peso)));
    tr.appendChild(texto("td", "+" + x.extra.toLocaleString("pt-BR",
      { minimumFractionDigits: 4, maximumFractionDigits: 4 }) + " p.p."));
    corpo.appendChild(tr);
  });
  var caixa = el("grafico-cesta");
  caixa.textContent = "";
  var svg = svgEl("svg", { viewBox: "0 0 720 280", role: "presentation" });
  var pontos = meses.map(function (x, i) {
    var px = 60 + i * 55;
    var py = 240 - (x.peso - 3.7) / (4.8 - 3.7) * 200;
    return px + "," + py.toFixed(1);
  }).join(" ");
  svg.appendChild(svgEl("polyline", { points: pontos, fill: "none",
    stroke: "#1e4d3b", "stroke-width": "4" }));
  meses.forEach(function (x, i) {
    var px = 60 + i * 55;
    var py = 240 - (x.peso - 3.7) / (4.8 - 3.7) * 200;
    svg.appendChild(svgEl("circle", { cx: px, cy: py, r: 5, fill: "#c8552e" }));
    if (i === 0 || i === 11) {
      var t = svgEl("text", { x: px, y: py - 14, "text-anchor": "middle",
        "font-size": "15", "font-weight": "bold", fill: "#22301f" });
      t.textContent = pct(x.peso);
      svg.appendChild(t);
    }
  });
  var eixo = svgEl("text", { x: 360, y: 272, "text-anchor": "middle",
    "font-size": "14", fill: "#5a6650" });
  eixo.textContent = "Peso efetivo do aluguel no acumulado de 12 meses — jan a dez/2027";
  svg.appendChild(eixo);
  caixa.appendChild(svg);
}

function listaAVerificar() {
  var ul = el("a-verificar");
  if (!(DADOS.a_verificar || []).length) {
    ul.appendChild(texto("li", "Nenhum item a verificar no dataset atual.", "estado-vazio"));
    return;
  }
  (DADOS.a_verificar || []).forEach(function (item) {
    ul.appendChild(texto("li", item.item + " — " + item.motivo +
      " (" + item.status + ")."));
  });
}

preencherMeses();
tabelaSerie();
listaAVerificar();
carregarMes();
desenharCesta();
el("mes").addEventListener("change", carregarMes);
el("aluguel").addEventListener("input", simular);
INDICES.forEach(function (ix) {
  el(ix.campo).addEventListener("input", simular);
});
el("variacao-cesta").addEventListener("input", desenharCesta);
el("exportar-csv").addEventListener("click", function () { exportar("csv"); });
el("exportar-json").addEventListener("click", function () { exportar("json"); });
el("exportar-texto").addEventListener("click", function () { exportar("texto"); });

/* Estados (A95): carregando sai após montar; dataset ausente vira erro
   com recuperação (recarregar), nunca página muda. */
(function estadosUi() {
  var carregando = el("estado-carregando");
  if (carregando) { carregando.remove(); }
  if (!DADOS.series || !DADOS.series.length) {
    var erro = texto("div", "", "estado-erro");
    erro.setAttribute("role", "alert");
    erro.appendChild(texto("p", "Não foi possível carregar o dataset de índices. Recarregue a página para tentar de novo."));
    var btn = texto("button", "Recarregar");
    btn.type = "button";
    btn.addEventListener("click", function () { window.location.reload(); });
    erro.appendChild(btn);
    document.querySelector("main").prepend(erro);
  }
})();
