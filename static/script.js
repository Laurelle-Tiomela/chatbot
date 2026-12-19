

const chatForm = document.getElementById("chat-form");

const questionInput = document.getElementById("question-input");

const chatMessages = document.getElementById("chat-messages");

const sendButton = document.getElementById("send-button");

const clearButton = document.getElementById("clear-chat");

const suggestionButtons = document.querySelectorAll(".suggestion");




function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message");

    if (sender === "user") {

        messageDiv.classList.add("user-message");

    } else {

        messageDiv.classList.add("bot-message");

    }

    const avatar = document.createElement("div");

    avatar.classList.add("avatar");

    avatar.textContent = sender === "user" ? "Vous" : "K";

    const messageContent = document.createElement("div");

    messageContent.classList.add("message-content");

   
    messageContent.textContent = message;

    messageDiv.appendChild(avatar);

    messageDiv.appendChild(messageContent);

    chatMessages.appendChild(messageDiv);

   
    chatMessages.scrollTop = chatMessages.scrollHeight;

}



function showLoading() {

    const loadingDiv = document.createElement("div");

    loadingDiv.id = "loading-message";

    loadingDiv.classList.add("loading-message");

    loadingDiv.textContent = "Votre assistant réfléchit...";

    chatMessages.appendChild(loadingDiv);

    chatMessages.scrollTop = chatMessages.scrollHeight;

}


function removeLoading() {

    const loadingDiv = document.getElementById("loading-message");

    if (loadingDiv) {

        loadingDiv.remove();

    }

}



async function sendQuestion(question) {

    question = question.trim();

    if (!question) {

        return;

    }

    
    addMessage(question, "user");

   
    questionInput.value = "";

    
    sendButton.disabled = true;

    showLoading();

    try {

       
        const response = await fetch("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });


        const data = await response.json();

        removeLoading();

        if (!response.ok) {

            throw new Error(data.answer || "Une erreur est survenue.");

        }

        
        addMessage(data.answer, "bot");

    } catch (error) {

        removeLoading();

        console.error("Erreur :", error);

        addMessage(
            "Impossible de contacter le serveur. Vérifiez que Flask est bien démarré.",
            "bot"
        );

    } finally {

        sendButton.disabled = false;

        questionInput.focus();

    }

}



chatForm.addEventListener("submit", function(event) {

    event.preventDefault();

    const question = questionInput.value;

    sendQuestion(question);

});



suggestionButtons.forEach(function(button) {

    button.addEventListener("click", function() {

        const question = button.dataset.question;

        sendQuestion(question);

    });

});




clearButton.addEventListener("click", function() {

    chatMessages.innerHTML = "";

    addMessage(
        "Bonjour ! Je suis votre assistant analytique. Posez-moi une question concernant les contrats, les clients, les primes ou les statuts.",
        "bot"
    );

});
