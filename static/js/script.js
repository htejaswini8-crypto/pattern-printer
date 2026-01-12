document.addEventListener('DOMContentLoaded', () => {
    const generateBtn = document.getElementById('generate-btn');
    const patternOutput = document.getElementById('pattern-output');
    const loadingIndicator = document.getElementById('loading');
    const sizeInput = document.getElementById('size');
    const sizeValue = document.getElementById('size-value');
    const typeInput = document.getElementById('pattern-type');
    const symbolInput = document.getElementById('symbol');

    // Update size display
    sizeInput.addEventListener('input', (e) => {
        sizeValue.textContent = e.target.value;
    });

    generateBtn.addEventListener('click', async () => {
        const type = typeInput.value;
        const size = sizeInput.value;
        const symbol = symbolInput.value || '*';

        if (!symbol) {
            alert("Please enter a symbol!");
            return;
        }

        // UI state for loading
        patternOutput.classList.add('hidden');
        loadingIndicator.classList.remove('hidden');
        generateBtn.disabled = true;
        generateBtn.textContent = 'Generating...';

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ type, size, symbol }),
            });

            const data = await response.json();

            if (response.ok) {
                // Formatting the array into a single string with newlines
                const text = data.pattern.join('\n');
                patternOutput.textContent = text;

                // Trigger animation
                patternOutput.classList.remove('hidden');
                patternOutput.classList.remove('fade-in');
                void patternOutput.offsetWidth; // trigger reflow
                patternOutput.classList.add('fade-in');
            } else {
                patternOutput.textContent = `Error: ${data.error}`;
                patternOutput.classList.remove('hidden');
            }
        } catch (error) {
            console.error('Error:', error);
            patternOutput.textContent = 'An error occurred while generating the pattern.';
            patternOutput.classList.remove('hidden');
        } finally {
            loadingIndicator.classList.add('hidden');
            generateBtn.disabled = false;
            generateBtn.textContent = 'Generate Pattern';
        }
    });

    // Generate initial pattern on load
    generateBtn.click();
});
