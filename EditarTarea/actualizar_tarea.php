<?php
header('Content-Type: application/json');
$conexion = new mysqli('localhost', 'root', '', 'gestor_tareas');

if ($conexion->connect_error) {
    echo json_encode(['success' => false, 'error' => 'Error de conexión: ' . $conexion->connect_error]);
    exit;
}
$conexion->set_charset("utf8mb4");

$data = json_decode(file_get_contents('php://input'), true);

if (
    !isset($data['id']) || !isset($data['titulo']) || !isset($data['descripcion']) ||
    !isset($data['fecha_limite']) || !isset($data['prioridad']) || !isset($data['estado'])
) {
    echo json_encode(['success' => false, 'error' => 'Faltan datos requeridos.']);
    exit;
}

$id = (int)$data['id'];
$titulo = $data['titulo'];
$descripcion = $data['descripcion'];
$fecha_limite = $data['fecha_limite'];
$prioridad = $data['prioridad'];
$estado = $data['estado'];

$sql = "UPDATE tareas SET titulo = ?, descripcion = ?, fecha_limite = ?, prioridad = ?, estado = ? WHERE id = ?";
$stmt = $conexion->prepare($sql);

if (!$stmt) {
    echo json_encode(['success' => false, 'error' => 'Error al preparar la consulta: ' . $conexion->error]);
    exit;
}

$stmt->bind_param("sssssi", $titulo, $descripcion, $fecha_limite, $prioridad, $estado, $id);

if ($stmt->execute()) {
    echo json_encode(['success' => true]);
} else {
    echo json_encode(['success' => false, 'error' => $stmt->error]);
}

$stmt->close();
$conexion->close();
?>