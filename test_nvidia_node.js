const https = require('https');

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
    'Content-Length': data.length
  }
};

console.log("Sending request to NVIDIA API...");

const req = https.request(options, res => {
  let responseBody = '';
  res.on('data', chunk => { responseBody += chunk; });
  res.on('end', () => {
    console.log(`STATUS: ${res.statusCode}`);
    console.log(`RESPONSE: ${responseBody}`);
    if (res.statusCode === 401) {
      console.log("\nCONCLUSION: The NVIDIA API key is invalid or unauthorized.");
    } else if (res.statusCode === 200) {
      console.log("\nCONCLUSION: Strategy successful! API key is PERFECT.");
    }
  });
});

req.on('error', error => {
  console.error("ERROR:", error);
});

req.write(data);
req.end();
