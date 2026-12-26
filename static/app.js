const generateBtn = document.getElementById("generateBtn");
const downloadBtn = document.getElementById("downloadBtn");
const apiKeyInput = document.getElementById("apiKey");
const docTypeSelect = document.getElementById("docType");
const promptInput = document.getElementById("prompt");
const outputPre = document.getElementById("output");
const statusDiv = document.getElementById("status");

let latestDocument = "";

generateBtn.addEventListener("click", async () => {
  const apiKey = apiKeyInput.value.trim();
  const prompt = promptInput.value.trim();
  const docType = docTypeSelect.value;

  statusDiv.classList.remove("error");
  if (!prompt) {
    statusDiv.textContent = "Please enter a prompt.";
    statusDiv.classList.add("error");
    return;
  }

  generateBtn.disabled = true;
  downloadBtn.disabled = true;
  statusDiv.textContent = "Generating document...";
  outputPre.textContent = "Contacting Groq API...";

  try {
    const resp = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ api_key: apiKey, prompt, doc_type: docType }),
    });
    const data = await resp.json();

    if (!resp.ok) {
      throw new Error(data.error || "Failed to generate document.");
    }

    latestDocument = data.document;
    outputPre.textContent = latestDocument;
    downloadBtn.disabled = false;
    statusDiv.textContent = `Document generated successfully (${data.model}).`;
  } catch (err) {
    outputPre.textContent = "Error: " + err.message;
    statusDiv.textContent = err.message;
    statusDiv.classList.add("error");
  } finally {
    generateBtn.disabled = false;
  }
});

downloadBtn.addEventListener("click", () => {
  if (!latestDocument) return;
  const blob = new Blob([latestDocument], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "generated_document.txt";
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
});
