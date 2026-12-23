$uri = "https://3000-agrj7n763skck6hp6sozm5fr5a.instabox.tech/mcp"
$headers = @{ "Accept" = "application/json, text/event-stream" }

$init = '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"ps-verify","version":"1.0"}}}'
Invoke-RestMethod -Uri $uri -Method Post -Headers $headers -ContentType "application/json" -Body $init
