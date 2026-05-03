const API_URL = "/chat";

document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("input").focus();
});

function handleKeyPress(event) {
  if (event.key === "Enter") {
    sendMessage();
  }
}

function quickAsk(question) {
  document.getElementById("input").value = question;
  sendMessage();
}

function escapeHTML(str) {
  return str.replace(/[&<>"']/g, function(m) {
    return ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;'
    })[m];
  });
}

async function sendMessage() {
  let inputElement = document.getElementById("input");
  let input = inputElement.value.trim();
  
  if (!input) return;

  let chat = document.getElementById("chat");
  chat.innerHTML += "<p class='you-msg'>" + escapeHTML(input) + "</p>";
  
  inputElement.value = "";
  chat.scrollTop = chat.scrollHeight;

  let typingId = "typing-" + Date.now();
  let typing = document.createElement("p");
  typing.id = typingId;
  typing.className = "bot-msg";
  typing.innerHTML = "<i>🤖 AI Assistant <span class='dots'></span></i>";
  chat.appendChild(typing);
  chat.scrollTop = chat.scrollHeight;

  try {
    let response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: input })
    });

    let data = await response.json();
    let responseText = Array.isArray(data.response) ? data.response.join("<br>") : data.response;
    
    let typingElement = document.getElementById(typingId);
    if (typingElement) typingElement.remove();

    chat.innerHTML += "<p class='bot-msg'>" + responseText.replace(/🤖\s*/g, "🤖 AI Assistant: ") + "</p>";
    chat.scrollTop = chat.scrollHeight;
  } catch (error) {
    let typingElement = document.getElementById(typingId);
    if (typingElement) typingElement.remove();

    chat.innerHTML += "<p class='bot-msg'>🤖 AI Assistant: <i>Something went wrong. Please try again.</i></p>";
    chat.scrollTop = chat.scrollHeight;
  }

  inputElement.focus();
}
