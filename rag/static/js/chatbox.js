
async function getSimilar(text) {
  payload = { 'query': text };


}

function createChatBox() {
  // parent div
  let chatBoxDiv = document.getElementById("chatbox");
  // create the text display window
  let textDiv = document.createElement('div');
  textDiv.id = "chatboxTextBox"
  textDiv.classList.add('chatBox')

  // create the text area input
  let textArea = document.createElement('textarea');
  textArea.classList.add('userInput');

  // create a slider
  // slider
  const slider = document.createElement("input");
  slider.type = "range";
  slider.min = "0";
  slider.max = "1";
  slider.step = "0.01";
  slider.value = "0.45"; // default

  // value display
  const valueSpan = document.createElement("span");
  valueSpan.textContent = slider.value;

  // update display when sliding
  slider.addEventListener("input", () => {
    valueSpan.textContent = slider.value;
  });

  // create submit button
  let submitBtn = document.createElement('button');
  // add class
  submitBtn.classList.add('submitBtn');
  submitBtn.textContent = "submit";
  submitBtn.addEventListener("click", async () => {
  // clear div
  textDiv.innerHTML = "";

    const message = textArea.value.trim();
    if (!message) return;

    console.log("Sending:", message);

    const response = await fetch("/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message: message, threshold: slider.value })
    });

    console.log("Status:", response.status);
    var data = await response.json();
    
    data.matches.forEach(element => {
      var subDiv = document.createElement('div');
      subDiv.classList.add('textBubble');
      subDiv.textContent = element.sentence + " (" + element.score.toFixed(2) + ")";
      // add to chatbox
      textDiv.appendChild(subDiv);
    });
  });

  // append to parent
  chatBoxDiv.appendChild(textDiv);
  chatBoxDiv.appendChild(textArea);
  chatBoxDiv.appendChild(valueSpan);
  chatBoxDiv.appendChild(slider);
  chatBoxDiv.appendChild(submitBtn);
}

document.addEventListener("DOMContentLoaded", (event) => {
  console.log("creating chatbox");
  createChatBox();
});