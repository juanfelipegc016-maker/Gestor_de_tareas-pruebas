<?php
$host = 'localhost';
$usuario = 'root';
$contrasena = ''; // Deja vacío si no tienes contraseña
$base_datos = 'gestor_tareas';

$conn = new mysqli($host, $usuario, $contrasena, $base_datos);

// Verifica la conexión
if ($conn->connect_error) {
    die("Error de conexión: " . $conn->connect_error);
}
?>