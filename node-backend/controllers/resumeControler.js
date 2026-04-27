const pythonService = require("../services/pythonService");

exports.uploadResume = async (req, res) => {
  try {
    console.log("FILE RECEIVED:", req.file); // 👈 ADD THIS

    if (!req.file) {
      return res.status(400).json({ error: "No file uploaded" });
    }

    const filePath = req.file.path;

    const result = await pythonService.processResume(filePath);

    res.json(result);

  } catch (err) {
    console.error(err);
    res.status(500).json({ error: "Upload failed" });
  }
};

exports.ask = async (req, res) => {
  try {
    const { query } = req.query;

    const result = await pythonService.askQuestion(query);

    res.json(result);
  } catch (err) {
    res.status(500).json({ error: "Ask failed" });
  }
};

exports.analyze = async (req, res) => {
  try {
    const result = await pythonService.analyzeResume();
    res.json(result);
  } catch (err) {
    res.status(500).json({ error: "Analyze failed" });
  }
};

exports.jobMatch = async (req, res) => {
  try {
    const { job_desc } = req.body;

    const result = await pythonService.jobMatch(job_desc);

    res.json(result);
  } catch (err) {
    res.status(500).json({ error: "Job match failed" });
  }
};