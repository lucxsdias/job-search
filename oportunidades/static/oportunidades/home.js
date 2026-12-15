function configurarLista(secao) {
  const cards = secao.querySelectorAll("article");
  const anterior = secao.querySelector(".anterior");
  const proxima = secao.querySelector(".proxima");
  const todas = secao.querySelector(".todas");
  let inicio = 0;
  let expandida = false;

  function atualizar() {
    const colunas = Number(getComputedStyle(secao).getPropertyValue("--colunas"));
    const ultimoInicio = Math.max(0, cards.length - colunas);
    inicio = Math.max(0, Math.min(inicio, ultimoInicio));

    cards.forEach((card, indice) => {
      card.hidden = !expandida && (indice < inicio || indice >= inicio + colunas);
    });
    anterior.disabled = expandida || inicio === 0;
    proxima.disabled = expandida || inicio === ultimoInicio;
    todas.textContent = expandida ? "Recolher" : "Ver todas";
    todas.setAttribute("aria-expanded", String(expandida));
  }

  anterior.onclick = () => {
    inicio--;
    atualizar();
  };
  proxima.onclick = () => {
    inicio++;
    atualizar();
  };
  todas.onclick = () => {
    expandida = !expandida;
    atualizar();
  };
  window.addEventListener("resize", atualizar);
  atualizar();
}

document.querySelectorAll("section").forEach(configurarLista);

document.querySelectorAll("article").forEach(card => {
  const abrir = card.querySelector(".abrir");
  const painel = card.querySelector("dialog");
  abrir.onclick = () => {
    painel.showModal();
    painel.scrollTop = 0;
  };
  painel.querySelector(".fechar").onclick = () => painel.close();
  // O próprio dialog trata Escape e dispara close nas duas formas de saída.
  painel.onclose = () => abrir.focus({ preventScroll: true });
});
