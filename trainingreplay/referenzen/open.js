const german = navigator.language.toLowerCase().startsWith("de");
const fragment = location.hash.slice(1);
const valid = fragment.length <= 6000 && /^v1\.[A-Za-z0-9_-]+$/.test(fragment);
const heading = document.getElementById("heading");
const description = document.getElementById("description");
const open = document.getElementById("open");

if (german) {
    document.documentElement.lang = "de";
    document.title = "Geteilte Referenzen · TrainingReplay";
    heading.textContent = "Geteilte YouTube-Referenzen";
    open.textContent = "In TrainingReplay öffnen";
}

if (valid) {
    description.textContent = german
        ? "Öffne den Link in einer aktuellen Android-Version von TrainingReplay und wähle den Ordner für den Import."
        : "Open the link in a current Android version of TrainingReplay and choose a folder to import the references.";
    open.href = "trainingreplay://references#" + fragment;
    open.hidden = false;
} else {
    description.textContent = german
        ? "Dieser Link ist unvollständig oder ungültig."
        : "This link is incomplete or invalid.";
}
