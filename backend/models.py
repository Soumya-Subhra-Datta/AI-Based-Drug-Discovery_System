from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Molecule(db.Model):
    __tablename__ = 'molecules'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    smiles = db.Column(db.String(255), nullable=False, unique=True)
    name = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    predictions = db.relationship('Prediction', backref='molecule', lazy=True, cascade="all, delete-orphan")
    candidates = db.relationship('CandidateMolecule', backref='molecule', lazy=True, cascade="all, delete-orphan")

class Prediction(db.Model):
    __tablename__ = 'predictions'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    molecule_id = db.Column(db.Integer, db.ForeignKey('molecules.id'), nullable=False)
    binding_affinity = db.Column(db.Float)
    drug_likeness_score = db.Column(db.Float)
    toxicity_risk = db.Column(db.String(50))
    solubility_estimate = db.Column(db.String(50))
    off_target_effects = db.Column(db.Text)
    ai_explanation = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class CandidateMolecule(db.Model):
    __tablename__ = 'candidate_molecules'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    original_molecule_id = db.Column(db.Integer, db.ForeignKey('molecules.id'), nullable=False)
    suggested_smiles = db.Column(db.String(255))
    improvement_score = db.Column(db.Float)
    reasoning = db.Column(db.Text)