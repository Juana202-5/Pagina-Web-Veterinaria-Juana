// Inicializar el arreglo desde localStorage o vacío si no hay datos
let citas = JSON.parse(localStorage.getItem("citas_veterinaria")) || [];

const form = document.getElementById("formCita");
const tabla = document.getElementById("tablaCitas");

form.addEventListener("submit", function(e){
    e.preventDefault();

    // Creamos el objeto con enfoque en Veterinaria
    let cita = {
        mascota: document.getElementById("nombre_mascota").value,
        especie: document.getElementById("especie").value, // Perro, Gato, etc.
        dueno: document.getElementById("nombre_dueno").value,
        telefono: document.getElementById("telefono").value,
        fecha: document.getElementById("fecha").value,
        hora: document.getElementById("hora").value,
        motivo: document.getElementById("motivo").value
    };

    // Guardar en el arreglo
    citas.push(cita);

    // Persistencia en LocalStorage con un nombre específico
    localStorage.setItem("citas_veterinaria", JSON.stringify(citas));

    form.reset();
    mostrarCitas();
});

function mostrarCitas(){
    // Limpiamos la tabla antes de reescribir
    tabla.innerHTML = "";

    citas.forEach((cita, index) => {
        tabla.innerHTML += `
            <tr>
                <td><strong>${cita.mascota}</strong> <br> <small>${cita.especie}</small></td>
                <td>${cita.dueno}</td>
                <td>${cita.telefono}</td>
                <td>${cita.fecha} @ ${cita.hora}</td>
                <td>${cita.motivo}</td>
                <td>
                    <button class="btn btn-danger btn-sm" onclick="eliminarCita(${index})">Eliminar</button>
                </td>
            </tr>
        `;
    });
}

// Función extra para poder limpiar citas viejas
function eliminarCita(index) {
    citas.splice(index, 1);
    localStorage.setItem("citas_veterinaria", JSON.stringify(citas));
    mostrarCitas();
}

// Cargar datos al abrir la página
mostrarCitas();