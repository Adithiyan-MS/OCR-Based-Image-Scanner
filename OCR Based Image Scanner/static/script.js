
function previewImage() {
    const fileInput = document.getElementById("imageInput");
    const previewContainer = document.getElementById("imagePreviewContainer");
    const imagePreview = document.getElementById("imagePreview");
  
    const file = fileInput.files[0];
    if (file) {
      const reader = new FileReader();
  
      reader.onload = function (e) {
        imagePreview.src = e.target.result;
        previewContainer.classList.remove("hidden");
      };
  
      reader.readAsDataURL(file);
    }
  }

  function performOCR() {
    const extractButton = document.getElementById("extractButton");
    const outputText = document.getElementById("outputText");
    const outputContainer = document.getElementById("outputContainer");
    const fileInput = document.getElementById("imageInput");
    const language = document.getElementById("languageSelect").value;
  
    if (!fileInput.files[0]) {
      alert("Please upload an image.");
      return;
    }

    extractButton.disabled = true;
    extractButton.innerHTML = "Processing... <span class='animate-spin inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full'></span>";
  
    const formData = new FormData();
    formData.append("image", fileInput.files[0]);
    formData.append("language", language);
  
    fetch("/ocr", {
      method: "POST",
      body: formData
    })
      .then((res) => res.json())
      .then((data) => {
        outputText.value = data.text || "No text found or an error occurred.";
        outputContainer.classList.remove("hidden");
  
        extractButton.disabled = false;
        extractButton.innerHTML = "Extract Text";
  
        const filename = data.filename || "ocr_output.txt";
        document.getElementById("downloadBtn").setAttribute("data-filename", filename);
      })
      .catch((err) => {
        console.error("OCR Error:", err);
        alert("Error performing OCR.");
        
        extractButton.disabled = false;
        extractButton.innerHTML = "Extract Text";
      });
  }
  
  function downloadText() {
    const text = document.getElementById("outputText").value;
    const filename = document.getElementById("downloadBtn").getAttribute("data-filename") || "ocr_output.txt";
  
    const blob = new Blob([text], { type: "text/plain;charset=utf-8" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = filename;
    link.click();
  }
  