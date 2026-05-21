<?php
include('conexion.php');  // Incluye la conexión desde la misma carpeta

header('Content-Type: application/json');

// Obtener el contenido JSON enviado desde el frontend
$data = json_decode(file_get_contents('php://input'), true);

// Validar que se haya enviado un ID
if (!isset($data['id'])) {
    echo json_encode(['error' => 'ID de tarea no proporcionado.']);
    exit;
}

$id = intval($data['id']);

// Ejecutar la eliminación
$sql = "DELETE FROM tareas WHERE id = ?";
$stmt = $conn->prepare($sql);
$stmt->bind_param('i', $id);

if ($stmt->execute()) {
    echo json_encode(['success' => true]);
} else {
    echo json_encode(['error' => 'Error al eliminar la tarea.']);
}

$stmt->close();
$conn->close();
?>