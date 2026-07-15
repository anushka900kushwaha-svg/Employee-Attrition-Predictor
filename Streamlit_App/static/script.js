document.getElementById('predictionForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    // UI Elements
    const btnText = document.querySelector('.btn-text');
    const btnLoader = document.getElementById('btnLoader');
    const resultCard = document.getElementById('resultCard');
    const predictionResult = document.getElementById('predictionResult');
    const predictionProb = document.getElementById('predictionProb');

    // Loading State
    btnText.classList.add('hidden');
    btnLoader.classList.remove('hidden');
    resultCard.classList.add('hidden');
    
    // Gather Data
    const formData = new FormData(e.target);
    const data = {};
    formData.forEach((value, key) => {
        data[key] = value;
    });

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok) {
            // Display Results
            predictionResult.textContent = `Will ${result.prediction}`;
            
            // Set colors based on outcome
            predictionResult.className = 'result-text'; // Reset
            predictionResult.classList.add(result.prediction.toLowerCase());

            const probPercentage = (result.probability * 100).toFixed(1);
            if(result.prediction === 'Leave') {
                predictionProb.textContent = `There is a ${probPercentage}% probability that this employee will leave.`;
            } else {
                predictionProb.textContent = `There is a ${(100 - probPercentage).toFixed(1)}% probability that this employee will stay.`;
            }

            resultCard.classList.remove('hidden');
        } else {
            alert(`Error: ${result.error}`);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to connect to the server. Make sure it is running.');
    } finally {
        // Reset Button
        btnLoader.classList.add('hidden');
        btnText.classList.remove('hidden');
    }
});
