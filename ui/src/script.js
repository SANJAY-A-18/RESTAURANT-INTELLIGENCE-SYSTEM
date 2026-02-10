const API = "http://127.0.0.1:8000";


/* ==================================================
   THEME MANAGEMENT
================================================== */

function initTheme() {
  const savedTheme = localStorage.getItem("theme") || "light";
  applyTheme(savedTheme);
}

function applyTheme(theme) {
  const body = document.body;

  if (theme === "dark") {
    body.classList.remove("light-theme");
    body.classList.add("dark-theme");
  } else {
    body.classList.remove("dark-theme");
    body.classList.add("light-theme");
  }

  localStorage.setItem("theme", theme);
  updateThemeIcons();
}

function toggleTheme() {
  const currentTheme = document.body.classList.contains("dark-theme")
    ? "dark"
    : "light";

  const newTheme = currentTheme === "dark" ? "light" : "dark";

  applyTheme(newTheme);
}

function updateThemeIcons() {
  const isDark = document.body.classList.contains("dark-theme");

  document.querySelectorAll(".theme-toggle").forEach((btn) => {
    const sun = btn.querySelector(".sun-icon");
    const moon = btn.querySelector(".moon-icon");

    if (isDark) {
      sun?.classList.add("hidden");
      moon?.classList.remove("hidden");
    } else {
      sun?.classList.remove("hidden");
      moon?.classList.add("hidden");
    }
  });
}


/* ==================================================
   VIEW NAVIGATION
================================================== */

function showView(viewId) {
  document
    .querySelectorAll(".view")
    .forEach((view) => view.classList.remove("active"));

  document.getElementById(viewId).classList.add("active");
}

function showUser() {
  showView("userView");
}

function showOwner() {
  showView("ownerView");
}

function logout() {
  showView("roleView");
  clearAllOutputs();
}

function clearAllOutputs() {
  document.getElementById("ratingOut").innerHTML = "";
  document.getElementById("cout").innerHTML = "";
  document.getElementById("kout").innerHTML = "";
  document.getElementById("aout").innerHTML = "";
}


/* ==================================================
   UTILITY FUNCTIONS
================================================== */

function setLoading(element, isLoading) {
  const button = element
    .closest(".card-body")
    ?.querySelector(".btn-primary");

  if (!button) return;

  if (isLoading) {
    button.classList.add("loading");
    button.disabled = true;
  } else {
    button.classList.remove("loading");
    button.disabled = false;
  }
}

function createOutputBox(label, value, type = "success") {
  const box = document.createElement("div");
  box.className = `output-box output-${type}`;

  const labelEl = document.createElement("div");
  labelEl.className = "output-label";
  labelEl.textContent = label;

  const valueEl = document.createElement("div");
  valueEl.className = "output-value";
  valueEl.textContent = value;

  box.append(labelEl, valueEl);
  return box;
}

function createErrorBox(message) {
  const box = document.createElement("div");
  box.className = "output-error";
  box.textContent = message;
  return box;
}

function createTableHTML(headers, rows) {
  const tableDiv = document.createElement("div");
  tableDiv.className = "table-wrapper";

  let html = "<table><thead><tr>";

  headers.forEach((header) => {
    html += `<th>${header}</th>`;
  });

  html += "</tr></thead><tbody>";

  rows.forEach((row) => {
    html += "<tr>";
    row.forEach((cell) => {
      html += `<td>${cell}</td>`;
    });
    html += "</tr>";
  });

  html += "</tbody></table>";

  tableDiv.innerHTML = html;
  return tableDiv;
}


/* ==================================================
   MODEL 1: RATING PREDICTION
================================================== */

async function predictRating() {
  const output = document.getElementById("ratingOut");
  output.innerHTML = "";

  const cost = document.getElementById("r1").value;
  const votes = document.getElementById("r2").value;
  const priceRange = document.getElementById("r3").value;
  const city = document.getElementById("r4").value;

  if (!cost || !votes || !priceRange || !city) {
    output.appendChild(createErrorBox("Please fill in all fields"));
    return;
  }

  try {
    setLoading(output, true);

    const params = new URLSearchParams({
      average_cost_for_two: cost,
      votes,
      price_range: priceRange,
      city,
    });

    const response = await fetch(`${API}/predict-rating?${params}`, {
      method: "POST",
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();

    output.appendChild(
      createOutputBox("Predicted Rating", data.predicted_rating.toFixed(2))
    );
  } catch (error) {
    console.error("Error:", error);
    output.appendChild(
      createErrorBox("Failed to predict rating. Please check your inputs and try again.")
    );
  } finally {
    setLoading(output, false);
  }
}


/* ==================================================
   MODEL 2: RECOMMENDATION SYSTEM
================================================== */

async function getRecommendations() {
  const output = document.getElementById("cout");
  output.innerHTML = "";

  const city = document.getElementById("c1").value;
  const cuisine = document.getElementById("c2").value;
  const maxCost = document.getElementById("c3").value;
  const minRating = document.getElementById("c4").value;

  if (!city || !cuisine || !maxCost || !minRating) {
    output.appendChild(createErrorBox("Please fill in all fields"));
    return;
  }

  try {
    setLoading(output, true);

    const params = new URLSearchParams({
      city,
      cuisine,
      max_cost: maxCost,
      min_rating: minRating,
    });

    const response = await fetch(`${API}/recommend?${params}`, {
      method: "POST",
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();

    if (!data.recommendations?.length) {
      output.appendChild(createErrorBox("No restaurants found matching your criteria"));
      return;
    }

    const headers = ["Restaurant", "Rating", "Cost", "Votes"];

    const rows = data.recommendations.map((r) => [
      r["Restaurant Name"],
      r["Aggregate rating"].toFixed(2),
      `₹${r["Average Cost for two"]}`,
      r["Votes"],
    ]);

    output.appendChild(createTableHTML(headers, rows));
  } catch (error) {
    console.error("Error:", error);
    output.appendChild(
      createErrorBox("Failed to get recommendations. Please check your inputs and try again.")
    );
  } finally {
    setLoading(output, false);
  }
}


/* ==================================================
   MODEL 3: CUISINE CLASSIFICATION
================================================== */

async function classifyCuisine() {
  const output = document.getElementById("kout");
  output.innerHTML = "";

  const cost = document.getElementById("k1").value;
  const votes = document.getElementById("k2").value;
  const city = document.getElementById("k3").value;
  const priceRange = document.getElementById("k4").value;

  if (!cost || !votes || !city || !priceRange) {
    output.appendChild(createErrorBox("Please fill in all fields"));
    return;
  }

  try {
    setLoading(output, true);

    const params = new URLSearchParams({
      average_cost_for_two: cost,
      votes,
      city,
      price_range: priceRange,
    });

    const response = await fetch(`${API}/classify-cuisine?${params}`, {
      method: "POST",
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();

    output.appendChild(
      createOutputBox("Predicted Cuisine", data.predicted_cuisine)
    );
  } catch (error) {
    console.error("Error:", error);
    output.appendChild(
      createErrorBox("Failed to classify cuisine. Please check your inputs and try again.")
    );
  } finally {
    setLoading(output, false);
  }
}


/* ==================================================
   OWNER: CITY ANALYTICS
================================================== */

async function loadAnalytics() {
  const output = document.getElementById("aout");
  output.innerHTML = "";

  const topN = document.getElementById("topN").value;

  if (!topN) {
    output.appendChild(createErrorBox("Please enter number of cities"));
    return;
  }

  try {
    setLoading(output, true);

    const response = await fetch(`${API}/location-analytics?top_n=${topN}`);

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const data = await response.json();

    if (!data.analytics?.length) {
      output.appendChild(createErrorBox("No analytics data available"));
      return;
    }

    const headers = [
      "City",
      "Restaurants",
      "Avg Rating",
      "Avg Cost",
      "Avg Votes",
    ];

    const rows = data.analytics.map((city) => [
      city.City,
      city.restaurant_count,
      city.avg_rating.toFixed(2),
      `₹${city.avg_cost_for_two.toFixed(0)}`,
      city.avg_votes.toFixed(0),
    ]);

    output.appendChild(createTableHTML(headers, rows));
  } catch (error) {
    console.error("Error:", error);
    output.appendChild(createErrorBox("Failed to load analytics. Please try again."));
  } finally {
    setLoading(output, false);
  }
}


/* ==================================================
   INITIALIZATION
================================================== */

document.addEventListener("DOMContentLoaded", () => {
  initTheme();
  showView("roleView");
});
