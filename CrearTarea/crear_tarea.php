<?php
header('Content-Type: application/json');
ini_set('display_errors', 1);
ini_set('display_startup_errors', 1);
error_reporting(E_ALL);

// --- Configuración de la Base de Datos ---
$conexion = new mysqli('localhost', 'root', '', 'gestor_tareas'); 

// Verificar conexión
if ($conexion->connect_error) {
    echo json_encode(['success' => false, 'error' => 'Error de conexión DB: ' . $conexion->connect_error]);
    exit;
}
// Establecer el charset a utf8mb4 (recomendado)
$conexion->set_charset("utf8mb4");

// --- Recibir los datos enviados por fetch ---
$json_data = file_get_contents('php://input');
$data = json_decode($json_data, true); // true para obtener un array asociativo

// Validar que recibimos los datos esperados
if (
    !$data || 
    !isset($data['titulo']) || 
    !isset($data['descripcion']) ||
    !isset($data['fecha_limite']) || 
    !isset($data['prioridad']) ||
    !isset($data['estado']) ||
    !isset($data['ID_Docente']) // Asegúrate de recibir id_docente
) {
    echo json_encode(['success' => false, 'error' => 'Faltan datos necesarios.']);
    exit;
}

// Obtener y limpiar los datos
$id_docente = intval($data['ID_Docente']);
$titulo = trim($data['titulo']);
$descripcion = trim($data['descripcion']);
$fecha_limite = $data['fecha_limite'];
$prioridad = $data['prioridad'];
$estado = $data['estado'];


// Validaciones Adicionales
if (empty($titulo)) {
    echo json_encode(['success' => false, 'error' => 'El título no puede estar vacío.']);
    exit;
}

if ($id_docente <= 0) {
    echo json_encode(['success' => false, 'error' => 'ID de Docente inválido.']);
    exit;
}

// --- Preparar la consulta SQL (Usando Sentencias Preparadas para seguridad) ---
$sql = "INSERT INTO tareas (ID_docente, titulo, descripcion, fecha_limite, prioridad, estado) VALUES (?, ?, ?, ?, ?, ?)";

$stmt = $conexion->prepare($sql);

if (!$stmt) {
    echo json_encode(['success' => false, 'error' => 'Error al preparar consulta: ' . $conexion->error]);
    exit;
}

$stmt = $conexion->prepare($sql);
$stmt->bind_param("isssss", $id_docente, $titulo, $descripcion, $fecha_limite, $prioridad, $estado);

if ($stmt->execute()) {
    echo json_encode(['success' => true]);
} else {
    echo json_encode(['success' => false, 'error' => 'Error al guardar: ' . $stmt->error]);
}

$stmt->close();
$conexion->close();
?>
