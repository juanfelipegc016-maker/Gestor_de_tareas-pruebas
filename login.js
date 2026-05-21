// Espera a que el DOM esté cargado
document.addEventListener('DOMContentLoaded', function() {

    const loginForm = document.getElementById('loginForm');
    const mensajeLogin = document.getElementById('mensajeLogin');

    loginForm.addEventListener('submit', function(event) {
        event.preventDefault(); // Prevenir envío tradicional

        // Obtener valores
        const correo = document.getElementById('correo').value.trim();
        const password = document.getElementById('password').value; // No hacer trim a la pass
        const tipoUsuario = document.getElementById('tipo').value;

        // Validación básica frontend
        if (!correo || !password || !tipoUsuario) {
            mensajeLogin.textContent = 'Por favor, complete todos los campos.';
            return;
        }

        mensajeLogin.textContent = 'Verificando...'; // Mensaje temporal

        // Preparar datos para enviar
        const datosLogin = {
            correo: correo,
            password: password,
            tipo: tipoUsuario
        };

        // Enviar datos al servidor PHP
        fetch('procesar_login.php', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(datosLogin)
        })
        .then(response => {
            if (!response.ok) {
                 // Captura errores HTTP del servidor
                return response.text().then(text => {
                    throw new Error('Error del servidor: ' + response.status + " " + text);
                 });
            }
            return response.json(); // Espera respuesta JSON
        })
        .then(data => {
            if (data.success) {
                mensajeLogin.textContent = '¡Inicio de sesión exitoso! Redirigiendo...';
                mensajeLogin.style.color = 'green';

                // Redirigir según el tipo de usuario devuelto por PHP
                if (data.userType === 'docente') {
                    window.location.href = 'menu_docente.html'; // O a Crear_Tarea.html si prefieres
                } else if (data.userType === 'estudiante') {
                    // Cambia esto a la página del menú del estudiante cuando la tengas
                    window.location.href = 'menu_estudiante.html';
                } else {
                     mensajeLogin.textContent = 'Tipo de usuario desconocido recibido del servidor.';
                     mensajeLogin.style.color = 'red';
                }

            } else {
                // Mostrar mensaje de error devuelto por PHP
                mensajeLogin.textContent = 'Error: ' + (data.error || 'Credenciales inválidas.');
                mensajeLogin.style.color = 'red';
            }
        })
        .catch(error => {
            console.error('Error en la solicitud fetch:', error);
            mensajeLogin.textContent = 'Error de conexión: ' + error.message;
            mensajeLogin.style.color = 'red';
        });
    });
});