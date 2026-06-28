const API_BASE = "http://127.0.0.1:8000";

function showPopup(message) {
  const popup = document.getElementById("popup");
  popup.innerText = message;
  popup.style.display = "block";
  setTimeout(() => {
    popup.style.display = "none";
  }, 5000); // auto-hide after 5 seconds
}

function showLink(elementId, url, label) {
  const el = document.getElementById(elementId);
  el.innerHTML = `<a href="${url}" target="_blank">${label}</a>`;
}

async function shortenUrl() {
  const longUrl = document.getElementById("longUrl").value.trim();
  const technique = document.getElementById("technique").value;

  if (!longUrl) {
    showPopup("⚠️ Please enter a valid URL.");
    return;
  }

  try {
    const response = await fetch(`${API_BASE}/shorten`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ long_url: longUrl, technique: technique })
    });

    const data = await response.json();
    if (data.short_url && data.short_url !== "invalid-url") {
      // clickable short link
      showLink("shortUrlOutput", `${API_BASE}/${data.short_url}`, `Short URL: ${API_BASE}/${data.short_url}`);
    } else {
      showPopup("⚠️ Invalid URL or technique.");
    }
  } catch (err) {
    showPopup("❌ Server error. Try again.");
  }
}

async function getOriginalUrl() {
  const shortUrl = document.getElementById("shortUrl").value.trim();

  if (!shortUrl) {
    showPopup("⚠️ Please enter a short code.");
    return;
  }

  try {
    const response = await fetch(`${API_BASE}/original/${shortUrl}`);
    const data = await response.json();

    if (data.original_url) {
      // clickable original link
      showLink("originalUrlOutput", data.original_url, `Original URL: ${data.original_url}`);
    } else {
      showPopup("❌ Not found in database.");
    }
  } catch (err) {
    showPopup("❌ Server error. Try again.");
  }
}
