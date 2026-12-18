<?php
declare(strict_types=1);

/*
 * ZenTR Studio contact form endpoint.
 * Recipient: info@zentrstudio.com
 * Requires PHP hosting with the mail() function configured by the host.
 */

header('Content-Type: application/json; charset=UTF-8');
header('Cache-Control: no-store, no-cache, must-revalidate, max-age=0');
header('X-Content-Type-Options: nosniff');

function respond(int $status, bool $success, string $message): void
{
    http_response_code($status);
    echo json_encode(
        ['success' => $success, 'message' => $message],
        JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES
    );
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, false, 'Method not allowed.');
}

if (!function_exists('mail')) {
    respond(503, false, 'Email delivery is not available on this hosting.');
}

$name = trim((string)($_POST['name'] ?? ''));
$email = trim((string)($_POST['email'] ?? ''));
$subject = trim((string)($_POST['subject'] ?? ''));
$message = trim((string)($_POST['message'] ?? ''));
$honeypot = trim((string)($_POST['website'] ?? ''));

/* Hidden anti-spam field. */
if ($honeypot !== '') {
    respond(422, false, 'Invalid submission.');
}

/* Basic server-side validation. */
if (
    $name === '' ||
    $email === '' ||
    $subject === '' ||
    $message === '' ||
    strlen($name) > 300 ||
    strlen($email) > 254 ||
    strlen($subject) > 450 ||
    strlen($message) > 10000 ||
    !filter_var($email, FILTER_VALIDATE_EMAIL)
) {
    respond(422, false, 'Please check the form fields.');
}

/* Prevent email header injection. */
$name = str_replace(["\r", "\n"], ' ', $name);
$subject = str_replace(["\r", "\n"], ' ', $subject);

/* Basic per-session submission limit. */
if (session_status() !== PHP_SESSION_ACTIVE) {
    @session_start();
}

if (
    isset($_SESSION['zentr_contact_last_sent']) &&
    (time() - (int)$_SESSION['zentr_contact_last_sent']) < 30
) {
    respond(429, false, 'Please wait before sending another message.');
}

$recipient = 'info@zentrstudio.com';
$sender = 'info@zentrstudio.com';

$mailSubject = 'ZenTR Studio - ' . $subject;
$encodedSubject = '=?UTF-8?B?' . base64_encode($mailSubject) . '?=';

$body = implode("\n", [
    'New project enquiry from the ZenTR Studio website',
    '',
    'Name: ' . $name,
    'Email: ' . $email,
    'Subject: ' . $subject,
    '',
    'Message:',
    $message,
    '',
    'Sent from: https://zentrstudio.com/contact.html'
]);

$headers = [
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'From: ZenTR Studio <' . $sender . '>',
    'Reply-To: ' . $email,
    'X-Mailer: PHP/' . PHP_VERSION
];

$sent = @mail(
    $recipient,
    $encodedSubject,
    $body,
    implode("\r\n", $headers)
);

if (!$sent) {
    respond(503, false, 'The hosting server could not accept the email.');
}

if (session_status() === PHP_SESSION_ACTIVE) {
    $_SESSION['zentr_contact_last_sent'] = time();
}

respond(200, true, 'Your message was accepted for sending.');
