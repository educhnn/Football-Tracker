
const fecha = new Date();

const opciones = {
    weekday: "long",
    year: "numeric",
    month: "long",
    day: "numeric"
};

const fechaFormateada = fecha.toLocaleDateString("es-MX", opciones);

const titulo = document.getElementById("fecha");

if (titulo) {
    titulo.textContent = "Partidos de hoy: " + fechaFormateada;
}


const timezone = Intl.DateTimeFormat().resolvedOptions().timeZone;

fetch("/timezone", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        timezone: timezone
    })
})
.then(response => response.json())
.then(data => {
    console.log(data);
});