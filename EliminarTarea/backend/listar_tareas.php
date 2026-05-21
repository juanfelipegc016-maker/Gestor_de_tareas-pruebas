<?php
include '../../backend/conexion.php'; // Ruta corregida

$sql = "SELECT ID, titulo, fecha_limite FROM tareas";
$result = $conn->query($sql);

$tareas = [];

if ($result && $result->num_rows > 0) {
    while ($row = $result->fetch_assoc()) {
        $tareas[] = $row;
    }
    echo json_encode($tareas);
} else {
    echo json_encode(["mensaje" => "No hay tareas registradas o error en la consulta."]);
}

$conn->close();
?>