CREATE DATABASE IF NOT EXISTS drug_discovery_db;
USE drug_discovery_db;

-- Drop tables in reverse order of dependencies to avoid foreign key constraints
DROP TABLE IF EXISTS candidate_molecules;
DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS molecules;
DROP TABLE IF EXISTS metadata;

CREATE TABLE molecules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    smiles VARCHAR(255) NOT NULL UNIQUE,
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    molecule_id INT NOT NULL,
    binding_affinity FLOAT,
    drug_likeness_score FLOAT,
    toxicity_risk VARCHAR(50),
    solubility_estimate VARCHAR(50),
    off_target_effects TEXT,
    ai_explanation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (molecule_id) REFERENCES molecules(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE candidate_molecules (
    id INT AUTO_INCREMENT PRIMARY KEY,
    original_molecule_id INT NOT NULL,
    suggested_smiles VARCHAR(255),
    improvement_score FLOAT,
    reasoning TEXT,
    FOREIGN KEY (original_molecule_id) REFERENCES molecules(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE metadata (
    id INT AUTO_INCREMENT PRIMARY KEY,
    key_name VARCHAR(50) UNIQUE NOT NULL,
    key_value VARCHAR(255)
);

-- Initialize version
INSERT INTO metadata (key_name, key_value) VALUES ('version', '1.0.0');