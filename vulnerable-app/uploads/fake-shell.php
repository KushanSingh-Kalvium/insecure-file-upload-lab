<?php
// Fake malicious PHP shell – for demo only
if(isset($_GET['cmd'])) {
    echo "Executing command: " . htmlspecialchars($_GET['cmd']);
    echo "<pre>h4ck3r_output_simulation</pre>";
} else {
    echo "Shell ready. Send ?cmd=ls";
}
?>
