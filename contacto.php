<?php
// Destinatario de los mensajes del formulario: cambiar al correo oficial antes de publicar.
const DESTINO = 'support@spcserver.com';
const LIMITE = 5; // envíos por IP cada hora

header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
function salir($ok, $err = '') { echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'error' => $err]); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); salir(false, 'Método no permitido'); }
$en = ($_POST['lang'] ?? '') === 'en';
if (!empty($_POST['web'])) salir(true);

$dir = dirname(__DIR__) . '/spc_contacto';
if (!is_dir($dir)) @mkdir($dir, 0700, true);
$fh = @fopen($dir . '/rl_' . hash('sha256', $_SERVER['REMOTE_ADDR'] ?? '') . '.json', 'c+');
if (!$fh || !flock($fh, LOCK_EX)) { http_response_code(503); salir(false, $en ? 'Could not send. Please call us.' : 'No se pudo enviar. Llámanos por teléfono.'); }
$t = array_filter(json_decode(stream_get_contents($fh) ?: '[]', true) ?: [], fn($x) => $x > time() - 3600);
if (count($t) >= LIMITE) { http_response_code(429); salir(false, $en ? 'Too many messages. Please try again later.' : 'Demasiados mensajes. Intenta más tarde.'); }

$limpio = fn($s, $n) => mb_substr(trim(str_replace(["\r", "\0"], '', (string)$s)), 0, $n);
$nombre = str_replace("\n", ' ', $limpio($_POST['nombre'] ?? '', 80));
$email = $limpio($_POST['email'] ?? '', 120);
$serv = str_replace("\n", ' ', $limpio($_POST['servicio'] ?? '', 40));
$msg = $limpio($_POST['mensaje'] ?? '', 3000);
if ($nombre === '' || $msg === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
  http_response_code(400); salir(false, $en ? 'Please fill in every field with a valid email.' : 'Completa todos los campos con un correo válido.');
}
$t[] = time(); ftruncate($fh, 0); rewind($fh);
if (fwrite($fh, json_encode(array_values($t))) === false) { http_response_code(503); salir(false, $en ? 'Could not send. Please call us.' : 'No se pudo enviar. Llámanos por teléfono.'); }
fflush($fh); flock($fh, LOCK_UN); fclose($fh);

$asunto = '=?UTF-8?B?' . base64_encode("Web SPC Server: $serv - $nombre") . '?=';
$cuerpo = "Nombre: $nombre\nCorreo: $email\nServicio: $serv\nIdioma: " . ($en ? 'EN' : 'ES') . "\n\n$msg\n";
$cab = "From: SPC Server <no-reply@spcserver.com>\r\nReply-To: $email\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n";
if (!mail(DESTINO, $asunto, chunk_split(base64_encode($cuerpo)), $cab)) { http_response_code(500); salir(false, $en ? 'Could not send. Please call us.' : 'No se pudo enviar. Llámanos por teléfono.'); }
salir(true);
