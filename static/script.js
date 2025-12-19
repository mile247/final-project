document.addEventListener('DOMContentLoaded', () => {
    const cityInput = document.getElementById('city-input');
    const getRecommendationBtn = document.getElementById('get-recommendation-btn');
    
    const loadingSpinner = document.getElementById('loading-spinner');
    const resultSection = document.getElementById('result-section');
    const errorMessage = document.getElementById('error-message');

    // API endpoint URL
    const apiUrl = '/api/recommendation';

    // Function to show/hide elements
    const showElement = (element) => element.classList.remove('hidden');
    const hideElement = (element) => element.classList.add('hidden');

    // Function to display results
    const displayResults = (data) => {
        document.getElementById('result-city').textContent = data.city;
        document.getElementById('result-temp').textContent = `${data.temperature.toFixed(1)} °C`;
        document.getElementById('result-description').textContent = data.description;
        
        const adviceList = document.getElementById('result-advice');
        adviceList.innerHTML = ''; // Clear previous results
        data.advice.forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            adviceList.appendChild(li);
        });

        hideElement(loadingSpinner);
        hideElement(errorMessage);
        showElement(resultSection);
    };

    // Function to display errors
    const displayError = (message) => {
        errorMessage.textContent = message;
        hideElement(loadingSpinner);
        hideElement(resultSection);
        showElement(errorMessage);
    };

    // Function to fetch recommendation from the backend
    const fetchRecommendation = async () => {
        const city = cityInput.value.trim();
        if (!city) {
            displayError('請輸入城市名稱！');
            return;
        }

        // Show loading spinner and hide previous results/errors
        showElement(loadingSpinner);
        hideElement(resultSection);
        hideElement(errorMessage);

        try {
            const response = await fetch(apiUrl, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ city: city }),
            });

            const data = await response.json();

            if (!response.ok) {
                // Handle HTTP errors (e.g., 404 Not Found, 500 Internal Server Error)
                const errorMsg = data.detail || `發生錯誤 (狀態碼: ${response.status})`;
                throw new Error(errorMsg);
            }
            
            displayResults(data);

        } catch (error) {
            console.error('Fetch error:', error);
            displayError(error.message || '無法連接到伺服器，請稍後再試。');
        }
    };

    // Event Listeners
    getRecommendationBtn.addEventListener('click', fetchRecommendation);

    cityInput.addEventListener('keypress', (event) => {
        // Allow submitting with the "Enter" key
        if (event.key === 'Enter') {
            fetchRecommendation();
        }
    });
});
