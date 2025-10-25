const apiUrl = 'http://localhost:5000/api/operaciones';

async function listar() {
    const resp = await fetch(apiUrl);
    const datos = await resp.json();
    const tbody = document.querySelector('#tabla tbody');
    tbody.innerHTML = '';
    datos.forEach(d => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${d.id}</td>
            <td>${d.descripcion}</td>
            <td>${d.valor}</td>
            <td>
              <button onclick="editar(${d.id}, '${d.descripcion}', ${d.valor})">Editar</button>
              <button onclick="eliminar(${d.id})">Eliminar</button>
            </td>
        `;
        tbody.appendChild(tr);
    });
}

async function crear() {
    const descripcion = document.getElementById('descripcion').value;
    const valor = parseFloat(document.getElementById('valor').value);
    await fetch(apiUrl, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ descripcion, valor })
    });
    listar();
}

async function editar(id, descripcion, valor) {
    const nuevaDesc = prompt("Nueva descripción:", descripcion);
    const nuevoVal = parseFloat(prompt("Nuevo valor:", valor));
    if (nuevaDesc !== null && !isNaN(nuevoVal)) {
        await fetch(`${apiUrl}/${id}`, {
            method: 'PUT',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ descripcion: nuevaDesc, valor: nuevoVal })
        });
        listar();
    }
}

async function eliminar(id) {
    if (confirm("¿Estás seguro de eliminar?")) {
        await fetch(`${apiUrl}/${id}`, { method: 'DELETE' });
        listar();
    }
}

document.getElementById('btnCrear').addEventListener('click', crear);

window.onload = listar;
