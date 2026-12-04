// Assign a letter grade based on a numeric score
function assignedScore(score) {
    if (score >= 90) {
        return "A";
    } else if (score >= 80) {
        return "B";
    } else if (score >= 70) {
        return "C";
    } else if (score >= 60) {
        return "D";
    } else {
        return "F";
    }
}

// Validete the input score
function validateInput(userInput) {
    if (userInput < 0 || userInput > 100) {
        return false;
    }
    return true;
}

// Get the score from user input and dispalay the assigned letter grade
function Main() {
    score = document.getElementById("Score").value;
    if (validateInput(score)) {
        alert("Your grade is: " + assignedScore(score));
    } else {
        alert("Please enter a score between 0 and 100.");
    }
}
