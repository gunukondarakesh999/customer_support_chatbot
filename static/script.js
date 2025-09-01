async function sendMsg() {
  let msg = document.getElementById("msg").value;
  if (!msg) return;

  let chat = document.getElementById("chat");
  chat.innerHTML += `<p class="user"><b>You:</b> ${msg}</p>`;

  let res = await fetch("/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message: msg})
  });

  let data = await res.json();
  chat.innerHTML += `<p class="bot"><b>Bot:</b> ${data.reply}</p>`;
  document.getElementById("msg").value = "";

  chat.scrollTop = chat.scrollHeight; // auto scroll
}
