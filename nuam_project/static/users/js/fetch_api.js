async function fetchCalificaciones() {
    try {
        const response = await fetch('/calificaciones/api/calificaciones/');
        if (!response.ok) throw new Error('Error al cargar calificaciones');
        const data = await response.json();
        console.log(data);
        // Aquí lógica para actualizar tabla o UI
    } catch (error) {
        console.error(error);
    }
}
