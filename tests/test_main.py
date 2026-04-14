"""
Tests para el endpoint raíz de la aplicación
"""

def test_read_root(client):
    """Test del endpoint raíz"""
    response = client.get("/")
    assert response.status_code == 200
    assert "mensaje" in response.json()
    assert "versión" in response.json()


def test_health_check(client):
    """Test del health check"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
