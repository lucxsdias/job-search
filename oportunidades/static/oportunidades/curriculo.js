const adicionarProjeto = document.querySelector("#adicionar-projeto");
const listaProjetos = document.querySelector("#lista-projetos");
const modeloProjeto = document.querySelector("#modelo-projeto");
const totalProjetos = document.querySelector("#id_projetos-TOTAL_FORMS");

adicionarProjeto.hidden = false;
adicionarProjeto.addEventListener("click", () => {
  const projeto = modeloProjeto.content.cloneNode(true);
  for (const elemento of projeto.querySelectorAll("[name], [id], [for]")) {
    for (const atributo of ["name", "id", "for"]) {
      const valor = elemento.getAttribute(atributo);
      if (valor !== null) {
        elemento.setAttribute(atributo, valor.replace("__prefix__", totalProjetos.value));
      }
    }
  }

  const nome = projeto.querySelector('input[type="text"]');
  listaProjetos.append(projeto);
  totalProjetos.value = Number(totalProjetos.value) + 1;
  nome.focus();
});
