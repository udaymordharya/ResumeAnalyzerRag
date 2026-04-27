const express = require("express");
const router = express.Router();
const multer = require("multer");

const {
  uploadResume,
  ask,
  analyze,
  jobMatch
} = require("../controllers/resumeControler");

// storage
const storage = multer.diskStorage({
  destination: "uploads/",
  filename: (req, file, cb) => {
    cb(null, file.originalname);
  },
});

const upload = multer({ storage });

router.post("/upload", upload.single("file"), uploadResume);
router.get("/ask", ask);
router.get("/analyze", analyze);
router.post("/job-match", jobMatch);

module.exports = router;