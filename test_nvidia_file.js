const https = require('https');
const fs = require('fs');

const API_KEY = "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";
const data = JSON.stringify({
  model: "google/gemma-2-2b-it",
  messages: [{ role: "user", content: "What is 2+2?" }],
  max_tokens: 50
});

const options = {
  hostname: 'integrate.api.nvidia.com',
  path: '/v1/chat/completions',
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
    'Content-Length': Buffer.byteLength(data)
  }
};

const req = https.request(options, res => {
  let responseBody = '';
  res.on('data', chunk => { responseBody += chunk; });
  res.on('end', () => {
    fs.writeFileSync('C:/Users/HP/business contract with ai scanning/nvidia_test_result.txt', 
      "STATUS: " + res.statusCode + "\nRESPONSE: " + responseBody);
  });
});

req.on('error', error => {
  fs.writeFileSync('C:/Users/HP/business contract with ai scanning/nvidia_test_result.txt', 
    "ERROR: " + error.toString());
});

req.write(data);
req.end();
