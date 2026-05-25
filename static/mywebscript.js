/**
 * Client-side script to run emotion detection.
 * Sends user text asynchronously and updates the UI response area.
 */
const RunSentimentAnalysis = () => {
    const textToAnalyze = document.getElementById("textToAnalyze").value;

    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function() {
        if (this.readyState === 4 && this.status === 200) {
            const resElement = document.getElementById("system_response");
            resElement.innerHTML = xhttp.responseText;
            
            // Apply premium style feedback states dynamically
            if (xhttp.responseText.includes("Invalid")) {
                resElement.className = "response-error";
            } else {
                resElement.className = "response-success";
            }
        }
    };
    xhttp.open("GET", "emotionDetector?textToAnalyze=" + encodeURIComponent(textToAnalyze), true);
    xhttp.send();
};
