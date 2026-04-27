const API = "http://localhost:5000/api";

async function uploadFile() {
  const fileInput = document.getElementById("fileInput");

  if (!fileInput.files.length) {
    alert("Please select a file");
    return;
  }

  const formData = new FormData();
  formData.append("file", fileInput.files[0]); // MUST be "file"

  const res = await fetch("http://localhost:5000/api/upload", {
    method: "POST",
    body: formData
  });

  const data = await res.json();

  console.log(data);

  document.getElementById("uploadResult").innerText =
    "ATS Score: " + data.ats_score;
};


async function askQuestion() {
  const q = document.getElementById("question").value;

  const res = await fetch(`${API}/ask?query=${encodeURIComponent(q)}`);
  const data = await res.json();

  document.getElementById("answer").innerText = data.answer;
}

async function analyze() {
  const res = await fetch(`${API}/analyze`);
  const data = await res.json();

  document.getElementById("analysis").innerText = data.analysis;
}