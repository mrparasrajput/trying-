<?php
// Database connection
$host = "localhost";
$user = "root";       // change if needed
$pass = "";           // change if needed
$db   = "missing_child_db";

$conn = new mysqli($host, $user, $pass, $db);

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$uploadDir = "uploads/";
if (!is_dir($uploadDir)) {
    mkdir($uploadDir, 0777, true);
}

$results = [];

if ($_SERVER["REQUEST_METHOD"] === "POST") {
    // Handle Register
    if (isset($_POST["name"]) && isset($_FILES["photo"])) {
        $name   = $_POST["name"];
        $age    = $_POST["age"] ?? null;
        $gender = $_POST["gender"] ?? "";
        $photoName = time() . "_" . basename($_FILES["photo"]["name"]);
        $photoPath = $uploadDir . $photoName;

        if (move_uploaded_file($_FILES["photo"]["tmp_name"], $photoPath)) {
            $stmt = $conn->prepare("INSERT INTO children (name, age, gender, photo) VALUES (?, ?, ?, ?)");
            $stmt->bind_param("siss", $name, $age, $gender, $photoName);
            $stmt->execute();
            $stmt->close();
            echo "<script>alert('Child registered successfully!');</script>";
        }
    }

    // Handle Search (dummy similarity for now)
    if (isset($_FILES["query"])) {
        $k = $_POST["k"] ?? 3;
        $threshold = $_POST["threshold"] ?? 0.6;

        $queryFile = time() . "_" . basename($_FILES["query"]["name"]);
        move_uploaded_file($_FILES["query"]["tmp_name"], $uploadDir . $queryFile);

        $sql = "SELECT * FROM children ORDER BY created_at DESC LIMIT ?";
        $stmt = $conn->prepare($sql);
        $stmt->bind_param("i", $k);
        $stmt->execute();
        $res = $stmt->get_result();
        while ($row = $res->fetch_assoc()) {
            $row["score"] = rand(50, 100) / 100; // Fake similarity
            $results[] = $row;
        }
        $stmt->close();
    }
}
?>
