from flask import Blueprint, request, jsonify
from models import db, Molecule, Prediction, CandidateMolecule
from ai_service import analyze_molecule

api_bp = Blueprint('api', __name__)

@api_bp.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    if not data or 'smiles' not in data:
        return jsonify({"error": "SMILES string is required"}), 400

    smiles = data['smiles'].strip()

    # Check if molecule exists
    molecule = Molecule.query.filter_by(smiles=smiles).first()
    if not molecule:
        molecule = Molecule(smiles=smiles, name=data.get('name', 'Unknown'))
        db.session.add(molecule)
        db.session.commit()

    # Call AI Service
    analysis_results = analyze_molecule(smiles)

    if not analysis_results:
        return jsonify({"error": "Failed to generate analysis"}), 500

    # Save Prediction
    prediction = Prediction(
        molecule_id=molecule.id,
        binding_affinity=analysis_results.get('binding_affinity'),
        drug_likeness_score=analysis_results.get('drug_likeness_score'),
        toxicity_risk=analysis_results.get('toxicity_risk'),
        solubility_estimate=analysis_results.get('solubility_estimate'),
        off_target_effects=analysis_results.get('off_target_effects'),
        ai_explanation=analysis_results.get('ai_explanation')
    )
    db.session.add(prediction)

    # Save Candidates
    for cand in analysis_results.get('candidates', []):
        candidate = CandidateMolecule(
            original_molecule_id=molecule.id,
            suggested_smiles=cand.get('suggested_smiles'),
            improvement_score=cand.get('improvement_score'),
            reasoning=cand.get('reasoning')
        )
        db.session.add(candidate)

    db.session.commit()

    return jsonify({
        "message": "Analysis complete",
        "molecule_id": molecule.id,
        "results": analysis_results
    }), 200

@api_bp.route('/history', methods=['GET'])
def get_history():
    molecules = Molecule.query.order_by(Molecule.created_at.desc()).limit(20).all()
    history = []
    
    for mol in molecules:
        latest_pred = Prediction.query.filter_by(molecule_id=mol.id).order_by(Prediction.created_at.desc()).first()
        history.append({
            "id": mol.id,
            "smiles": mol.smiles,
            "name": mol.name,
            "date": mol.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "drug_likeness": latest_pred.drug_likeness_score if latest_pred else None
        })
        
    return jsonify(history), 200