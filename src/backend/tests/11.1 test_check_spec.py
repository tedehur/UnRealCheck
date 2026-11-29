# File: src/backend/tests/test_check_spec.py
import pytest
import numpy as np
from unittest.mock import MagicMock, patch
from models.check_spec import CheckSpec, ScorePhysique

class TestCheckSpec:
    def test_calculate_deviation_spectral(self):
        """Test la déviation spectrale d'un check."""
        check = CheckSpec("test_spectral", "Physics", "Spectral Coherence")
        
        # Mock de paramètres attendus
        params_attendu = {
            'spectral_signature_ci': 'Normal(μ=3000, σ=2)',
            'source_luminosite_ci': 'Normal(μ=1.0, σ=0.5)'
        }
        
        frame_mock = np.zeros((100, 100, 3))
        
        # Test de déviation
        result = check(frame_mock, {}, params_attendu)
        
        assert result.nom_check == "test_spectral"
        assert isinstance(result.suspect, (int, float))
    
    def test_calculate_deviation_contrast(self):
        """Test la déviation de contraste selon le mode d'éclairage."""
        check = CheckSpec("test_contrast", "Physics", "Contrast Mode")
        
        params_attendu = {
            'source_luminosite_ci': 'Normal(μ=0.4, σ=0.15)',
            'spectral_signature_ci': 'GENERAL'
        }
        
        frame_mock = np.ones((50, 50, 3))
        
        result = check(frame_mock, {}, params_attendu)
        
        assert result.suspect > 0
        
    def test_invalid_params_returns_default(self):
        """Test que les paramètres invalides retournent un score de défaut."""
        check = CheckSpec("test_default", "Physics", "Default Behavior")
        
        params_attendu = {}
        frame_mock = np.zeros((10, 10, 3))
        
        result = check(frame_mock, {}, params_attendu)
        
        assert isinstance(result.suspect, float)
