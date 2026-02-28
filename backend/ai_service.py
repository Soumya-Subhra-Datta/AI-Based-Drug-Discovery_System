import json
import requests
from config import Config

def analyze_molecule(smiles):
    api_key = Config.CEREBRAS_API_KEY
    url = "https://api.cerebras.ai/v1/chat/completions"
    
    prompt = f"""
    Analyze the following molecule represented by the SMILES string: {smiles}
    You must return ONLY a valid JSON object matching the exact structure below. No markdown formatting, no explanations outside the JSON.
    
    Structure:
    {{
        "binding_affinity": (float, e.g., -8.5),
        "drug_likeness_score": (float between 0 and 1, e.g., 0.82),
        "toxicity_risk": (string, e.g., "Low", "Medium", "High"),
        "solubility_estimate": (string, e.g., "Poor", "Moderate", "Good", "High"),
        "off_target_effects": (string, brief explanation of potential off-target effects),
        "ai_explanation": (string, natural language reasoning for the predictions),
        "candidates": [
            {{
                "suggested_smiles": (string, a valid improved SMILES),
                "improvement_score": (float, expected improvement in binding/likeness),
                "reasoning": (string, why this variation is suggested)
            }}
        ]
    }}
    """
    
    # Fallback to simulated response if no API key is provided
    if not api_key or api_key == 'your_api_key_here':
        print("WARNING: Cerebras API key missing or default. Using simulated fallback data.")
        return _get_simulated_response(smiles)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-oss-120b",
        "messages": [
            {"role": "system", "content": "You are an expert computational chemist AI. Always return strict, valid JSON without markdown blocks."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        
        response_data = response.json()
        content = response_data['choices'][0]['message']['content'].strip()
        
        # Clean up potential markdown formatting from the AI response
        if content.startswith('```json'):
            content = content[7:]
        if content.endswith('```'):
            content = content[:-3]
            
        return json.loads(content)
        
    except Exception as e:
        print(f"Error communicating with Cerebras API: {str(e)}")
        print("Falling back to simulated response.")
        return _get_simulated_response(smiles)

def _get_simulated_response(smiles):
    return {
        "binding_affinity": -7.2,
        "drug_likeness_score": 0.78,
        "toxicity_risk": "Low",
        "solubility_estimate": "Moderate",
        "off_target_effects": "Slight potential for off-target binding with certain kinase receptors due to hydrogen bonding characteristics.",
        "ai_explanation": "Based on simulated analysis of structural motifs, the molecule exhibits acceptable lipophilicity and molecular weight within Lipinski's Rule of 5. The binding affinity is predicted to be moderate to strong.",
        "candidates": [
            {
                "suggested_smiles": f"{smiles}F",
                "improvement_score": 0.25,
                "reasoning": "Addition of a fluorine atom may increase metabolic stability and lipophilicity, potentially improving binding affinity."
            },
            {
                "suggested_smiles": f"{smiles}O",
                "improvement_score": 0.15,
                "reasoning": "Hydroxyl addition to increase aqueous solubility and alter hydrogen bonding profile."
            }
        ]
    }