async function calculate(operation) {

    try {

        const num1 = document.getElementById("num1").value;
        const num2 = document.getElementById("num2").value;

        const url =
            `http://127.0.0.1:8000/${operation}?a=${num1}&b=${num2}`;

        console.log("Request URL:", url);

        const response = await fetch(url);

        const data = await response.json();

        console.log("Response Data:", data);

        document.getElementById("result").innerText =
            "Result: " + (data.result ?? data.error);

    } catch (error) {

        console.error("FULL ERROR:", error);

        document.getElementById("result").innerText =
            "Error connecting to backend";
    }
}