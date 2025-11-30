let tasks = [];

// Toast
function toast(msg) {
    const t = document.createElement("div");
    t.className = "toast";
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(() => t.classList.add("show"), 50);
    setTimeout(() => t.remove(), 2500);
}

// Add task
document.getElementById("add-task-btn").addEventListener("click", () => {
    const title = document.getElementById("title").value.trim();
    const due_date = document.getElementById("due_date").value;
    const estimated_hours = Number(document.getElementById("estimated_hours").value);
    const importance = Number(document.getElementById("importance").value);

    if (!title || !due_date || !estimated_hours || !importance) {
        toast("⚠️ Please fill all fields!");
        return;
    }

    tasks.push({ title, due_date, estimated_hours, importance });
    toast("✔ Task added!");
});

// Bulk upload
document.getElementById("load-bulk-btn").addEventListener("click", () => {
    try {
        const parsed = JSON.parse(document.getElementById("bulk-json").value);
        tasks = parsed;
        toast("✔ Bulk tasks loaded!");
    } catch {
        toast("❌ Invalid JSON!");
    }
});

// Analyze
document.getElementById("analyze-btn").addEventListener("click", async () => {
    const resultsDiv = document.getElementById("results");
    resultsDiv.innerHTML = "<div class='loading'>Analyzing...</div>";

    const strategy = document.getElementById("strategy").value;

    try {
        const response = await fetch(
            `http://127.0.0.1:8000/api/tasks/analyze/?strategy=${strategy}`,
            {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ tasks }),
            }
        );

        const data = await response.json();
        resultsDiv.innerHTML = "";

        data.tasks.forEach(task => {
            const card = document.createElement("div");
            card.className = "task-card";

            if (task.score >= 70) card.classList.add("high");
            else if (task.score >= 40) card.classList.add("medium");
            else card.classList.add("low");

            card.innerHTML = `
                <h3>${task.title}</h3>
                <p class="score">⭐ Score: <strong>${task.score}</strong></p>
                <p class="explain">${task.explanation}</p>
            `;

            resultsDiv.appendChild(card);
        });

    } catch (err) {
        resultsDiv.innerHTML = "❌ Failed to analyze tasks.";
        console.error(err);
    }
});
