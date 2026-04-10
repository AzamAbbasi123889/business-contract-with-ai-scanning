$headers = @{
    "Authorization" = "Bearer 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"
    "Content-Type" = "application/json"
}

$body = @{
    "model" = "google/gemma-2-2b-it"
    "messages" = @(
        @{
            "role" = "user"
            "content" = "What is 2+2?"
        }
    )
    "max_tokens" = 10
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "https://integrate.api.nvidia.com/v1/chat/completions" -Method Post -Headers $headers -Body $body
    $response | ConvertTo-Json | Out-File "c:\Users\HP\business contract with ai scanning\api_result.txt"
} catch {
    $_.Exception.Response | Out-File "c:\Users\HP\business contract with ai scanning\api_result.txt"
}
