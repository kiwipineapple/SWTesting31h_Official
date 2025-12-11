<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PHP Test Page - XAMPP</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
        }
        .info-box {
            background-color: #e8f4fc;
            border-left: 4px solid #3498db;
            padding: 15px;
            margin: 15px 0;
        }
        .success {
            background-color: #d4edda;
            border-left: 4px solid #28a745;
            color: #155724;
            padding: 10px;
            margin: 10px 0;
        }
        .error {
            background-color: #f8d7da;
            border-left: 4px solid #dc3545;
            color: #721c24;
            padding: 10px;
            margin: 10px 0;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #f2f2f2;
        }
        .php-info {
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 15px 0;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>PHP Test Page for XAMPP</h1>
        
        <div class="info-box">
            <h2>Server Information</h2>
            <p><strong>Server Software:</strong> <?php echo $_SERVER['SERVER_SOFTWARE']; ?></p>
            <p><strong>PHP Version:</strong> <?php echo phpversion(); ?></p>
            <p><strong>Server Name:</strong> <?php echo $_SERVER['SERVER_NAME']; ?></p>
            <p><strong>Document Root:</strong> <?php echo $_SERVER['DOCUMENT_ROOT']; ?></p>
        </div>

        <?php
        // Basic PHP functionality test
        $test_variable = "Hello, PHP is working!";
        $current_time = date("Y-m-d H:i:s");
        $random_number = rand(1, 100);
        ?>
        
        <div class="success">
            <h2>PHP Basic Test</h2>
            <p><?php echo $test_variable; ?></p>
            <p><strong>Current Server Time:</strong> <?php echo $current_time; ?></p>
            <p><strong>Random Number:</strong> <?php echo $random_number; ?></p>
        </div>

        <?php
        // Database connection test (if MySQL is enabled)
        $db_connected = false;
        $db_error = "";
        
        try {
            $pdo = new PDO("mysql:host=localhost", "root", "");
            $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
            $db_connected = true;
        } catch(PDOException $e) {
            $db_error = $e->getMessage();
        }
        ?>
        
        <div class="<?php echo $db_connected ? 'success' : 'error'; ?>">
            <h2>Database Connection Test</h2>
            <?php if($db_connected): ?>
                <p>✅ MySQL database connection successful!</p>
            <?php else: ?>
                <p>❌ MySQL database connection failed: <?php echo $db_error; ?></p>
                <p><em>Note: This is normal if MySQL is not running or credentials are different.</em></p>
            <?php endif; ?>
        </div>

        <div class="php-info">
            <h2>PHP Configuration</h2>
            <table>
                <tr>
                    <th>Setting</th>
                    <th>Value</th>
                </tr>
                <tr>
                    <td>Max Execution Time</td>
                    <td><?php echo ini_get('max_execution_time'); ?> seconds</td>
                </tr>
                <tr>
                    <td>Memory Limit</td>
                    <td><?php echo ini_get('memory_limit'); ?></td>
                </tr>
                <tr>
                    <td>Upload Max Filesize</td>
                    <td><?php echo ini_get('upload_max_filesize'); ?></td>
                </tr>
                <tr>
                    <td>Post Max Size</td>
                    <td><?php echo ini_get('post_max_size'); ?></td>
                </tr>
            </table>
        </div>

        <div class="info-box">
            <h2>PHP Info Link</h2>
            <p>For detailed PHP configuration information, visit the <a href="phpinfo.php">phpinfo.php</a> page.</p>
        </div>
    </div>
</body>
</html>