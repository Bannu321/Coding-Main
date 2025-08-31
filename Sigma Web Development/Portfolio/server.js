// server.js
const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");

const app = express();
const port = 3000;

// --- Middleware ---
app.use(cors());
app.use(express.json({ limit: "1mb" })); // parse JSON

// --- MongoDB Connection ---
const dbURI = "mongodb://localhost:27017/portfolioDB";
mongoose
  .connect(dbURI)
  .then(() => console.log("✅ Successfully connected to MongoDB"))
  .catch((err) => console.error("❌ Error connecting to MongoDB:", err));

// --- Mongoose Schemas & Models ---
const opts = { timestamps: true, versionKey: false };

// Contact
const contactSchema = new mongoose.Schema(
  {
    name: { type: String, required: true, trim: true },
    email: { type: String, required: true, trim: true },
    message: { type: String, required: true, trim: true },
  },
  opts
);
const Contact = mongoose.model("Contact", contactSchema);

// Project
const projectSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true },
    description: { type: String, required: true, trim: true },
    img: { type: String, default: "" },
    tags: [{ type: String, trim: true }],
    link: { type: String, required: true, trim: true }, // GitHub / website
  },
  opts
);
const Project = mongoose.model("Project", projectSchema);

// Certificate
const certificateSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true },
    issuer: { type: String, required: true, trim: true },
    date: { type: String, required: true, trim: true }, // e.g., "Aug 2024"
    link: { type: String, required: true, trim: true }, // Credly / LinkedIn / GDrive
  },
  opts
);
const Certificate = mongoose.model("Certificate", certificateSchema);

// --- Routes ---
// Contact
app.post("/api/contact", async (req, res) => {
  try {
    const { name, email, message } = req.body || {};
    if (!name || !email || !message) {
      return res.status(400).json({ msg: "Please enter all fields." });
    }
    const saved = await Contact.create({ name, email, message });
    res.status(201).json({ msg: "Message received!", contact: saved });
  } catch (err) {
    console.error("Error saving contact:", err);
    res.status(500).json({ msg: "Server error, please try again." });
  }
});

// Projects
app.get("/api/projects", async (_req, res) => {
  try {
    const projects = await Project.find().sort({ createdAt: -1 });
    res.json(projects);
  } catch {
    res.status(500).json({ msg: "Server error fetching projects." });
  }
});
app.post("/api/projects", async (req, res) => {
  try {
    const { title, description, img, tags, link } = req.body || {};
    if (!title || !description || !link) {
      return res.status(400).json({ msg: "Missing required fields." });
    }
    const saved = await Project.create({
      title,
      description,
      img: img || "",
      tags: Array.isArray(tags) ? tags : [],
      link,
    });
    res.status(201).json(saved);
  } catch (err) {
    console.error(err);
    res.status(500).json({ msg: "Server error saving project." });
  }
});
app.put("/api/projects/:id", async (req, res) => {
  try {
    const updated = await Project.findByIdAndUpdate(req.params.id, req.body, {
      new: true,
    });
    if (!updated) return res.status(404).json({ msg: "Project not found" });
    res.json(updated);
  } catch {
    res.status(500).json({ msg: "Server error updating project." });
  }
});
app.delete("/api/projects/:id", async (req, res) => {
  try {
    const deleted = await Project.findByIdAndDelete(req.params.id);
    if (!deleted) return res.status(404).json({ msg: "Project not found" });
    res.json({ msg: "Project deleted" });
  } catch {
    res.status(500).json({ msg: "Server error deleting project." });
  }
});

// Certificates
app.get("/api/certificates", async (_req, res) => {
  try {
    const certificates = await Certificate.find().sort({ createdAt: -1 });
    res.json(certificates);
  } catch {
    res.status(500).json({ msg: "Server error fetching certificates." });
  }
});
app.post("/api/certificates", async (req, res) => {
  try {
    const { title, issuer, date, link } = req.body || {};
    if (!title || !issuer || !date || !link) {
      return res.status(400).json({ msg: "Missing required fields." });
    }
    const saved = await Certificate.create({ title, issuer, date, link });
    res.status(201).json(saved);
  } catch {
    res.status(500).json({ msg: "Server error saving certificate." });
  }
});
app.put("/api/certificates/:id", async (req, res) => {
  try {
    const updated = await Certificate.findByIdAndUpdate(
      req.params.id,
      req.body,
      { new: true }
    );
    if (!updated) return res.status(404).json({ msg: "Certificate not found" });
    res.json(updated);
  } catch {
    res.status(500).json({ msg: "Server error updating certificate." });
  }
});
app.delete("/api/certificates/:id", async (req, res) => {
  try {
    const deleted = await Certificate.findByIdAndDelete(req.params.id);
    if (!deleted) return res.status(404).json({ msg: "Certificate not found" });
    res.json({ msg: "Certificate deleted" });
  } catch {
    res.status(500).json({ msg: "Server error deleting certificate." });
  }
});

// --- Start ---
app.listen(port, () => {
  console.log(`🚀 Server is running on http://localhost:${port}`);
});
