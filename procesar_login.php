<?php
// Iniciar la sesión AL PRINCIPIO DE TODO
session_start();

// --- Configuración de la Base de Datos --- (Igual que en crear_tarea.php)
$db_host = 'localhost';
$db_user = 'root';
$db_pass = '';
$db_name = 'gestor_tareas'; // Asegúrate que sea el nombre correcto

// --- Conexión a la Base de Datos ---
$conexion = new mysqli($db_host, $db_user, $db_pass, $db_name);
if ($conexion->connect_error) {
    header('Content-Type: application/json');
    echo json_encode(['success' => false, 'error' => 'Error de conexión DB: ' . $conexion->connect_error]);
    exit;
}
$conexion->set_charset("utf8mb4");

// --- Recibir datos JSON del fetch ---
$json_data = file_get_contents('php://input');
$data = json_decode($json_data, true);

// --- Validar datos recibidos ---
if (!$data || !isset($data['correo']) || !isset($data['password']) || !isset($data['tipo'])) {
    header('Content-Type: application/json');
    echo json_encode(['success' => false, 'error' => 'Faltan datos necesarios.']);
    $conexion->close();
    exit;
}

$correo = trim($data['correo']);
$password = $data['password']; // Contraseña sin trim
$tipo = $data['tipo']; // 'docente' o 'estudiante'

// --- Determinar la tabla y campos según el tipo de usuario ---
$tabla = '';
$campo_id = '';
$campo_nombre = 'Nombre'; // Asumiendo que ambas tablas tienen una columna 'Nombre'
$campo_correo = 'CorreoElectronico';
$campo_pass = 'Contrasena';

if ($tipo === 'docente') {
    $tabla = 'Docente';
    $campo_id = 'ID_Docente';
} elseif ($tipo === 'estudiante') {
    $tabla = 'Estudiante';
    $campo_id = 'ID_Estudiante';
} else {
    header('Content-Type: application/json');
    echo json_encode(['success' => false, 'error' => 'Tipo de usuario inválido.']);
    $conexion->close();
    exit;
}

// --- Preparar y ejecutar la consulta para buscar al usuario por correo ---
// Usamos $tabla que definimos antes
$sql = "SELECT $campo_id, $campo_nombre, $campo_pass FROM $tabla WHERE $campo_correo = ?";
$stmt = $conexion->prepare($sql);

if ($stmt === false) {
    header('Content-Type: application/json');
    echo json_encode(['success' => false, 'error' => 'Error al preparar consulta: ' . $conexion->error]);
    $conexion->close();
    exit;
}

$stmt->bind_param("s", $correo);
$stmt->execute();
$resultado = $stmt->get_result();

$respuesta_final = ['success' => false]; // Respuesta por defecto

if ($resultado->num_rows === 1) {
    // Usuario encontrado, obtener sus datos
    $usuario = $resultado->fetch_assoc();
    $id_usuario = $usuario[$campo_id];
    $nombre_usuario = $usuario[$campo_nombre];
    $hash_contrasena_bd = $usuario[$campo_pass]; // La contraseña HASHEADA de la BD

    // --- ¡¡Verificar la contraseña!! ---
    // Compara la contraseña enviada por el usuario ($password) con el hash guardado ($hash_contrasena_bd)
    if (password_verify($password, $hash_contrasena_bd)) {
        // ¡Contraseña correcta! Iniciar sesión.
        $_SESSION['user_id'] = $id_usuario; // Guardamos ID genérico
        $_SESSION['user_name'] = $nombre_usuario;
        $_SESSION['user_type'] = $tipo; // Guardamos 'docente' o 'estudiante'

        // Guardar ID específico del tipo para usarlo después fácilmente
        if ($tipo === 'docente') {
            $_SESSION['id_docente'] = $id_usuario;
        } elseif ($tipo === 'estudiante') {
            $_SESSION['id_estudiante'] = $id_usuario;
        }

        $respuesta_final['success'] = true;
        $respuesta_final['userType'] = $tipo; // Informar al JS qué tipo de usuario es

    } else {
        // Contraseña incorrecta
        $respuesta_final['error'] = 'Contraseña incorrecta.';
    }
} else {
    // Usuario no encontrado con ese correo
    $respuesta_final['error'] = 'Correo electrónico no registrado o tipo de usuario incorrecto.';
}

// --- Cerrar statement y conexión ---
$stmt->close();
$conexion->close();

// --- Enviar respuesta JSON al frontend ---
header('Content-Type: application/json');
echo json_encode($respuesta_final);

?>