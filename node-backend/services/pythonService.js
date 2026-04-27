const axios = require("axios");
const fs = require("fs");
const FormData = require("form-data");

const PYTHON_URL = "http://localhost:8001";

exports.processResume = async (filePath) => {
  const formData = new FormData();
  formData.append("file", fs.createReadStream(filePath));

  const response = await axios.post(
    `${PYTHON_URL}/process`,
    formData,
    {
      headers: formData.getHeaders(),
    }
  );

  return response.data;
};

exports.askQuestion = async (query) => {
  const response = await axios.get(
    `${PYTHON_URL}/ask?query=${encodeURIComponent(query)}`
  );

  return response.data;
};

exports.analyzeResume = async () => {
  const response = await axios.get(`${PYTHON_URL}/analyze`);
  return response.data;
};

exports.jobMatch = async (jobDesc) => {
  const response = await axios.post(
    `${PYTHON_URL}/job-match`,
    null,
    { params: { job_desc: jobDesc } }
  );

  return response.data;
};