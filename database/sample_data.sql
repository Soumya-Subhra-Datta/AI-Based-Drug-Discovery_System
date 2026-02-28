USE drug_discovery_db;

-- Insert a sample molecule (Aspirin)
INSERT IGNORE INTO molecules (smiles, name) VALUES ('CC(=O)OC1=CC=CC=C1C(=O)O', 'Aspirin');

-- Insert sample prediction
INSERT INTO predictions (molecule_id, binding_affinity, drug_likeness_score, toxicity_risk, solubility_estimate, off_target_effects, ai_explanation) 
VALUES (1, -6.5, 0.85, 'Low', 'High', 'Potential slight COX-1 inhibition leading to GI issues.', 'Aspirin is a well-known NSAID. Its structural features make it highly drug-like and soluble, though it carries known low-level toxicity risks typical of NSAIDs.');

-- Insert sample candidate
INSERT INTO candidate_molecules (original_molecule_id, suggested_smiles, improvement_score, reasoning)
VALUES (1, 'CC(=O)OC1=CC=CC=C1C(=O)NC', 0.15, 'Amide derivative might improve gastric tolerance while maintaining efficacy.');