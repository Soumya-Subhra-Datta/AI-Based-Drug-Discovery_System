const API_BASE_URL = 'http://127.0.0.1:5000/api';

document.addEventListener('DOMContentLoaded', () => {
    loadHistory();

    const form = document.getElementById('analyze-form');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const smiles = document.getElementById('smiles').value;
        const name = document.getElementById('mol_name').value;
        
        await analyzeMolecule(smiles, name);
    });
});

async function analyzeMolecule(smiles, name) {
    const submitBtn = document.getElementById('submit-btn');
    const loadingSection = document.getElementById('loading');
    const resultsSection = document.getElementById('results');

    // UI Updates
    submitBtn.disabled = true;
    resultsSection.classList.add('hidden');
    loadingSection.classList.remove('hidden');

    try {
        const response = await fetch(`${API_BASE_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ smiles, name })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.statusText}`);
        }

        const data = await response.json();
        populateResults(data.results);
        
        // Refresh history
        loadHistory();
        
        resultsSection.classList.remove('hidden');
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to analyze molecule. Ensure backend is running.');
    } finally {
        submitBtn.disabled = false;
        loadingSection.classList.add('hidden');
    }
}

function populateResults(results) {
    document.getElementById('res-binding').innerText = results.binding_affinity;
    document.getElementById('res-likeness').innerText = results.drug_likeness_score;
    document.getElementById('res-toxicity').innerText = results.toxicity_risk;
    document.getElementById('res-solubility').innerText = results.solubility_estimate;
    
    document.getElementById('res-offtarget').innerText = results.off_target_effects;
    document.getElementById('res-explanation').innerText = results.ai_explanation;

    const candidatesList = document.getElementById('candidates-list');
    candidatesList.innerHTML = ''; // Clear old

    if (results.candidates && results.candidates.length > 0) {
        results.candidates.forEach(cand => {
            const div = document.createElement('div');
            div.className = 'candidate-card';
            div.innerHTML = `
                <p><strong>SMILES:</strong> ${cand.suggested_smiles}</p>
                <p><strong>Exp. Improvement:</strong> +${cand.improvement_score}</p>
                <p><strong>Reasoning:</strong> ${cand.reasoning}</p>
            `;
            candidatesList.appendChild(div);
        });
    } else {
        candidatesList.innerHTML = '<p>No optimizations suggested.</p>';
    }
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE_URL}/history`);
        if (!response.ok) return;

        const history = await response.json();
        const tbody = document.getElementById('history-body');
        tbody.innerHTML = '';

        history.forEach(item => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${item.date}</td>
                <td>${item.name || 'Unknown'}</td>
                <td style="font-family: monospace;">${item.smiles}</td>
                <td>${item.drug_likeness !== null ? item.drug_likeness : 'N/A'}</td>
            `;
            tbody.appendChild(tr);
        });
    } catch (error) {
        console.error('Failed to load history:', error);
    }
}