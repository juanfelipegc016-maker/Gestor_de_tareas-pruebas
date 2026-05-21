<?php
header('Content-Type: application/json');
$conexion = new mysqli('localhost', 'root', '', 'gestor_tareas');

if ($conexion->connect_error) {
    echo json_encode(['error' => 'Error de conexión: ' . $conexion->connect_error]);
    exit;
}

$conexion->set_charset("utf8mb4");

$id = isset($_GET['id']) ? (int)$_GET['id'] : 0;

$sql = "SELECT id, titulo, descripcion, fecha_limite, prioridad, estado FROM tareas WHERE id = ?";
$stmt = $conexion->prepare($sql);
if (!$stmt) {
    echo json_encode(['error' => 'Error al preparar: ' . $conexion->error]);
    exit;
}

$stmt->bind_param("i", $id);
$stmt->execute();
$resultado = $stmt->get_result();

if ($fila = $resultado->fetch_assoc()) {
    echo json_encode($fila);
} else {
    echo json_encode(['error' => 'Tarea no encontrada.']);
}

$stmt->close();
$conexion->close();
?>