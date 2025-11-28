// Prevent double form submission on vote button
document.addEventListener("DOMContentLoaded", function () {
    const voteForms = document.querySelectorAll("form.vote-form");

    voteForms.forEach(form => {
        form.addEventListener("submit", function () {
            const btn = form.querySelector("button");
            if (btn) {
                btn.disabled = true;
                btn.innerText = "Voting...";
            }
        });
    });
});


// Simple client-side form validation for login/register forms
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;

    const inputs = form.querySelectorAll("input");

    for (let input of inputs) {
        if (input.hasAttribute("required") && input.value.trim() === "") {
            alert("Please fill all required fields.");
            return false;
        }
    }
    return true;
}


// Auto-hide alerts (success & error messages)
setTimeout(() => {
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach(alert => {
        alert.style.opacity = "0";
        alert.style.transition = "opacity 0.7s";
        setTimeout(() => alert.remove(), 700);
    });
}, 3000);


// Confirm before vote submission
function confirmVote(candidateName) {
    return confirm("Are you sure you want to vote for " + candidateName + "?");
}
