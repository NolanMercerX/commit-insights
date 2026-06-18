const express = require("express");

const app = express();

app.get("/health", (req, res) => {
  res.json({
    status: "ok",
    uptime: process.uptime()
  });
});

app.listen(3000, () => {
  console.log("API running on port 3000");
});
