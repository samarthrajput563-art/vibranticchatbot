const input = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");
const chatContainer = document.getElementById("chatContainer");

/* =========================
CHAT HISTORY
========================= */

let chatHistory = JSON.parse(
localStorage.getItem("vibrantic_chat")
) || [];

function saveHistory() {

localStorage.setItem(
"vibrantic_chat",
JSON.stringify(chatHistory)
);

}

function loadHistory() {

chatContainer.innerHTML = "";

chatHistory.forEach(msg => {

if(msg.role === "user") {

addUserMessage(
msg.text,
false
);

}

if(msg.role === "ai") {

addAIMessage(
msg.text,
false
);

}

});

scrollBottom();

}

/* =========================
GREETING
========================= */

function updateGreeting() {

const greeting =
document.querySelector("h1");

if(!greeting) return;

const hour =
new Date().getHours();

let text = "";

if(hour < 12){

text = "Good Morning";

}
else if(hour < 18){

text = "Good Afternoon";

}
else{

text = "Good Evening";

}

greeting.textContent = text;

}

/* =========================
USER MESSAGE
========================= */

function addUserMessage(
text,
save=true
){

const wrapper =
document.createElement("div");

wrapper.className =
"message user-wrapper";

wrapper.innerHTML = `

<div class="user-message">

${text}

</div>

`;

chatContainer.appendChild(
wrapper
);

if(save){

chatHistory.push({
role:"user",
text:text
});

saveHistory();

}

scrollBottom();

}

/* =========================
AI MESSAGE
========================= */

function addAIMessage(
text,
save=true
){

const wrapper =
document.createElement("div");

wrapper.className =
"message ai-wrapper";

wrapper.innerHTML = `

<div class="ai-message">

<p>${text}</p>

<button class="copy-btn">

📋 Copy

</button>

</div>

`;

chatContainer.appendChild(
wrapper
);

const btn =
wrapper.querySelector(".copy-btn");

btn.addEventListener(
"click",
()=>{

navigator.clipboard.writeText(
text
);

btn.innerText =
"✅ Copied";

setTimeout(()=>{

btn.innerText =
"📋 Copy";

},1500);

}
);

if(save){

chatHistory.push({
role:"ai",
text:text
});

saveHistory();

}

scrollBottom();

}

/* =========================
AUTO SCROLL
========================= */

function scrollBottom(){

chatContainer.scrollTop =
chatContainer.scrollHeight;

}

/* =========================
TYPING ANIMATION
========================= */

function showTyping(){

const typing =
document.createElement("div");

typing.id = "typing";

typing.className =
"message ai-wrapper";

typing.innerHTML = `

<div class="ai-message">

<div class="typing">

<span></span> <span></span> <span></span>

</div>

</div>

`;

chatContainer.appendChild(
typing
);

scrollBottom();

}

function removeTyping(){

const typing =
document.getElementById("typing");

if(typing){

typing.remove();

}

}

/* =========================
SEND MESSAGE
========================= */

async function sendMessage(){

const text =
input.value.trim();

if(!text) return;

addUserMessage(text);

input.value = "";

showTyping();

try{

const response =
await fetch(
"http://127.0.0.1:8000/chat",
{
method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
message:text
})

}
);

const data = await response.json();
removeTyping();

console.log("DATA =", data);
console.log("TYPE =", typeof data);

if (!data) {
    addAIMessage("Backend returned NULL");
    return;
}

addAIMessage(data.response);

}
catch(error){

console.error("FULL ERROR:", error);

removeTyping();

addAIMessage(
"⚠️ Backend Connection Failed"
);

}

}

/* =========================
EVENTS
========================= */

sendButton.addEventListener(
"click",
sendMessage
);

input.addEventListener(
"keydown",
(e)=>{

if(
e.key==="Enter" &&
!e.shiftKey
){

e.preventDefault();

sendMessage();

}

}
);

/* =========================
STARTUP
========================= */

updateGreeting();
loadHistory();

document
.getElementById("researchBtn")
.addEventListener("click", () => {

    input.value =
    "research ";

    input.focus();

});

document
.getElementById("contentBtn")
.addEventListener("click", () => {

    input.value =
    "blog ";

    input.focus();

});

document
.getElementById("createAgentBtn")
.addEventListener("click", () => {

    document
.getElementById("agentModal")
.classList.remove(
"hidden"
);
});


document
.getElementById("analyzeWebsiteBtn")
.addEventListener(
"click",
async ()=>{

const url = prompt(
"Enter Website URL"
);

if(!url) return;

addUserMessage(
"Analyze Website: " + url
);

showTyping();

try{

const response =
await fetch(
"http://127.0.0.1:8000/analyze-website",
{
method:"POST",

headers:{
"Content-Type":
"application/json"
},

body:JSON.stringify({
url:url
})
}
);

const data =
await response.json();

console.log("Website API Response:");
console.log(data);

const suggestions =
Array.isArray(data.suggestions)
? data.suggestions.join(", ")
: "No suggestions available";

removeTyping();

addAIMessage(

`
Website Analysis

Summary:
${data.summary}

SEO Score:
${data.seo_score}

`

);

}
catch(error){

    console.error("ANALYZE ERROR :",error);

removeTyping();

addAIMessage(
"Website Analysis Failed"
);

}

});

const modal =
document.getElementById(
"agentModal"
);

document
.getElementById("createAgentBtn")
.addEventListener(
"click",
()=>{

modal.classList.remove(
"hidden"
);

}
);

document
.getElementById("closeModalBtn")
.addEventListener(
"click",
()=>{

modal.classList.add(
"hidden"
);

}
);

document
.getElementById("saveAgentBtn")
.addEventListener(
"click",
()=>{

const name =
document.getElementById(
"agentName"
).value;

const type =
document.getElementById(
"agentType"
).value;

addAIMessage(
`Agent Created:

Name: ${name}

Type: ${type}`
);

modal.classList.add(
"hidden"
);

}
);
