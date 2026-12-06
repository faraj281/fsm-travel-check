// Client UI Action, Work Order Task [wm_task], formulaire classique.
// Onclick: return openTravelCheck();
function openTravelCheck() {
  var modal = new GlideModal('u_fsm_travel_check', false, 1060);
  modal.setTitle('Relais · Faisabilité du déplacement');
  modal.setPreference('fsm_number', g_form.getValue('number'));
  modal.render();
  return false;
}
