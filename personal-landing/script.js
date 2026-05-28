(function(){
  document.getElementById('year').textContent = new Date().getFullYear();

  // Placeholder: função para atualizar dinamicamente a bio/nome/role
  // Se quiser que eu preencha automaticamente com conteúdo do Instagram, diga e eu tento baixar as miniaturas e a bio.
  window.updateProfile = function(profile){
    if(profile.name) document.getElementById('name').textContent = profile.name;
    if(profile.role) document.getElementById('role').textContent = profile.role;
    if(profile.bio) document.getElementById('bio').textContent = profile.bio;
  }
})();
