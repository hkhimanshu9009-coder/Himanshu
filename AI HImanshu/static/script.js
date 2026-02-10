const toggle = document.getElementById("themeToggle");

toggle.addEventListener("click", () => {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        toggle.textContent = "☀️";
        localStorage.setItem("theme", "dark");
    } else {
        toggle.textContent = "🌙";
        localStorage.setItem("theme", "light");
    }
});

// Load saved theme
if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark");
    toggle.textContent = "☀️";
}

// Enter key support for chat
document.getElementById("userInput").addEventListener("keypress", (e) => {
    if (e.key === "Enter") sendMessage();
});

async function sendMessage() {
    const input = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");
    const sendBtn = document.getElementById("sendBtn");

    if (!input.value.trim()) return;

    const userMsg = input.value;
    input.value = "";

    // User message
    chatBox.innerHTML += `<div class="msg user">${userMsg}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;

    // Loading state
    sendBtn.disabled = true;
    chatBox.innerHTML += `<div class="msg ai" id="loading">...</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const res = await fetch("http://127.0.0.1:5000/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: userMsg })
        });

        const data = await res.json();

        // Remove loading
        document.getElementById("loading").remove();

        // AI reply
        chatBox.innerHTML += `<div class="msg ai">${data.reply}</div>`;
    } catch (error) {
        document.getElementById("loading").remove();
        chatBox.innerHTML += `<div class="msg ai">Sorry, something went wrong. Please try again.</div>`;
    }

    sendBtn.disabled = false;
    chatBox.scrollTop = chatBox.scrollHeight;
}