
// =================================
// RESUME FILE UPLOAD
// =================================

const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("fileName");
const uploadArea = document.getElementById("uploadArea");


// Show selected file name
resumeInput.addEventListener("change", function () {

    const file = this.files[0];

    if (file) {

        if (!file.name.toLowerCase().endsWith(".pdf")) {
            alert("Please upload a PDF file.");
            this.value = "";
            fileName.textContent = "No file selected";
            return;
        }

        fileName.textContent = "✓ Selected: " + file.name;
    }

});


// =================================
// DRAG AND DROP FUNCTIONALITY
// =================================

uploadArea.addEventListener("dragover", function (event) {

    event.preventDefault();

    uploadArea.classList.add("dragover");

});


uploadArea.addEventListener("dragleave", function () {

    uploadArea.classList.remove("dragover");

});


uploadArea.addEventListener("drop", function (event) {

    event.preventDefault();

    uploadArea.classList.remove("dragover");

    const files = event.dataTransfer.files;

    if (files.length > 0) {

        const file = files[0];

        if (file.type !== "application/pdf" &&
            !file.name.toLowerCase().endsWith(".pdf")) {

            alert("Please upload a PDF file.");
            return;

        }

        resumeInput.files = files;

        fileName.textContent = "✓ Selected: " + file.name;

    }

});


// =================================
// FORM SUBMISSION
// =================================

const analyzerForm = document.getElementById("analyzerForm");
const analyzeButton = document.getElementById("analyzeButton");


analyzerForm.addEventListener("submit", function (event) {

    if (!resumeInput.files.length) {

        event.preventDefault();

        alert("Please upload your resume first.");

        return;

    }

    analyzeButton.disabled = true;

    analyzeButton.textContent = "Analyzing Your Resume...";

});
