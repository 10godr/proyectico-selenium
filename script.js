const ciudades = {
  "Santo Domingo": ["Santo Domingo Este", "Distrito Nacional"],
  "Santiago": ["Cienfuegos", "Licey"],
  "Neyba": ["Puerto Plata", "El Camaño", "El Tanque"]
};

const estado = document.getElementById("estado");
const ciudad = document.getElementById("ciudad");

for (const nombre of Object.keys(ciudades)) {
  estado.add(new Option(nombre, nombre));
}

// La ciudad depende del estado elegido
estado.addEventListener("change", () => {
  ciudad.length = 1;
  const lista = ciudades[estado.value] || [];
  ciudad.options[0].text = lista.length ? "Elige una ciudad" : "Primero el estado";
  lista.forEach(c => ciudad.add(new Option(c, c)));
  ciudad.disabled = lista.length === 0;
});

// Al elegir una imagen, se muestra su nombre y una vista previa
const imagen = document.getElementById("imagen");
imagen.addEventListener("change", () => {
  const archivo = imagen.files[0];
  const vista = document.getElementById("vista-previa");
  document.getElementById("subir-texto").textContent =
    archivo ? `${archivo.name} · Toca para cambiarla` : "Toca aquí para subir tu foto";
  vista.hidden = !archivo;
  if (archivo) vista.src = URL.createObjectURL(archivo);
});

// Poner fecha al reves, saldria con el año primero, pero quiero dia/mes/año
function formatearFecha(valor) {
  if (!valor) return "";
  const [anio, mes, dia] = valor.split("-");
  return `${dia}/${mes}/${anio}`;
}

// Al enviar, se muestran los datos debajo
document.getElementById("formulario").addEventListener("submit", (e) => {
  e.preventDefault();
  const f = e.target;
  const hobbies = [...f.querySelectorAll('input[name="hobby"]:checked')].map(h => h.value);
  const datos = {
    "Nombre": f.nombre.value + " " + f.apellido.value,
    "Correo": f.correo.value,
    "Género": f.genero.value,
    "Teléfono": f.telefono.value,
    "Nacimiento": formatearFecha(f.nacimiento.value),
    "Materias": f.materias.value,
    "Hobbies": hobbies.join(", "),
    "Foto": f.imagen.files[0] ? f.imagen.files[0].name : "",
    "Dirección": f.direccion.value,
    "Estado": f.estado.value,
    "Ciudad": f.ciudad.value
  };
  const dl = document.getElementById("datos");
  dl.innerHTML = "";
  for (const [k, v] of Object.entries(datos)) {
    const dt = document.createElement("dt");
    const dd = document.createElement("dd");
    dt.textContent = k;
    dd.textContent = v || "No indicado";
    dl.append(dt, dd);
  }
  document.getElementById("resultado").classList.add("visible");
});
