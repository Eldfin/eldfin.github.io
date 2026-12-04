"use strict";

// The fragment is processed only on the recipient's device. No invitation
// information is sent to the web host or any external services.
function invitationFromHash(hash) {
  const source = new URLSearchParams(hash.replace(/^#/, ""));
  for (const key of ["code", "person", "url", "key"]) {
    if (source.getAll(key).length > 1) return null;
  }
  const code = (source.get("code") || "").toLowerCase();
  const person = source.get("person") || "";
  const url = source.get("url") || "";
  const key = source.get("key") || "";
  if (!/^(?:[a-f0-9]{32}|[2-9a-hj-np-z]{8})$/.test(code)) return null;
  if (person && !/^[A-Za-z0-9:_-]{1,100}$/.test(person)) return null;
  if (url.length > 300 || key.length > 4096) return null;
  const params = new URLSearchParams({ code });
  if (person) params.set("person", person);
  if (url) params.set("url", url);
  if (key) params.set("key", key);
  return {
    open: "essviora://einladung?" + params.toString(),
    display: code.length === 8 ? code.toUpperCase() : code
  };
}

function renderInvitation() {
  const invite = invitationFromHash(location.hash);
  document.getElementById("valid").hidden = !invite;
  document.getElementById("invalid").hidden = !!invite;
  if (!invite) return;
  document.getElementById("open-app").href = invite.open;
  document.getElementById("invite-code").textContent = invite.display;
  document.getElementById("copy-code").onclick = async () => {
    const status = document.getElementById("copy-status");
    try {
      await navigator.clipboard.writeText(invite.display);
      status.textContent = "Code kopiert.";
    } catch {
      status.textContent = "Bitte den angezeigten Code markieren und kopieren.";
    }
  };
}
renderInvitation();
window.addEventListener("hashchange", renderInvitation);
