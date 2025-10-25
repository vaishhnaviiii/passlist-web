console.log("✅ JavaScript loaded successfully");

document.addEventListener("DOMContentLoaded", () => {
    const analyzeForm = document.getElementById("analyzeForm");
    const analyzeResult = document.getElementById("strengthResult");

    const generateForm = document.getElementById("generateForm");

    // Password Analyzer
    analyzeForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const password = document.getElementById("passwordInput").value.trim();

        if (password.length < 8) {
            analyzeResult.innerHTML = `<p class="text-danger">⚠️ Password must be at least 8 characters long.</p>`;
            return;
        }

        const response = await fetch("/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ password })
        });

        const data = await response.json();
        analyzeResult.innerHTML = `
            <h5>Strength: <span class="text-${data.color}">${data.score_text}</span></h5>
            <p>${data.feedback}</p>
        `;
    });

    // Wordlist Generator
    generateForm.addEventListener("submit", async (e) => {
        e.preventDefault();

        const name = document.getElementById("nameInput").value.trim();
        const pet = document.getElementById("petInput").value.trim();
        const date = document.getElementById("dateInput").value.trim();

        if (!name && !pet && !date) {
            alert("Please fill at least one field to generate a custom wordlist.");
            return;
        }

        const response = await fetch("/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ name, pet, date })
        });

        if (response.ok) {
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement("a");
            a.href = url;
            a.download = "custom_wordlist.txt";
            a.click();
            window.URL.revokeObjectURL(url);
        } else {
            alert("❌ Error generating wordlist.");
        }
    });
});
